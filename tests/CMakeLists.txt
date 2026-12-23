# Test harness: in-house and minimal (ADR-025). No third-party test framework.

# enable_testing(), the timeout and include(CTest) live in the ROOT CMakeLists.txt:
# add_test() in a subdirectory is only visible to ctest when the test subsystem was
# enabled in the root scope.

add_library(gusworld_test_harness STATIC
  harness/check.cpp
  harness/test_registry.cpp
  harness/runner.cpp)
target_include_directories(gusworld_test_harness PUBLIC
  ${CMAKE_CURRENT_SOURCE_DIR}/harness)
gusworld_apply_compile_options(gusworld_test_harness)

# Self-test executables. Only gusworld_harness_selftest is a plain green gate.
# The red and empty ones exist to prove the harness refuses, and are run by
# expect_exit.cmake, which turns their expected failure into a passing test.
add_executable(gusworld_harness_selftest
  harness/main.cpp
  selftest/selftest_pass.cpp)
add_executable(gusworld_harness_selftest_red
  harness/main.cpp
  selftest/selftest_red.cpp)
add_executable(gusworld_harness_selftest_empty
  harness/main.cpp)

foreach(selftest_target IN ITEMS
    gusworld_harness_selftest
    gusworld_harness_selftest_red
    gusworld_harness_selftest_empty)
  target_link_libraries(${selftest_target} PRIVATE gusworld_test_harness)
  gusworld_apply_compile_options(${selftest_target})
endforeach()

set(expect_exit_script ${CMAKE_CURRENT_SOURCE_DIR}/cmake/expect_exit.cmake)

add_test(NAME harness_selftest
  COMMAND gusworld_harness_selftest)

add_test(NAME harness_selftest_list
  COMMAND ${CMAKE_COMMAND}
    -DEXE=$<TARGET_FILE:gusworld_harness_selftest>
    -DARGS_TEXT=--list
    -DEXPECT_RC=0
    -DREQUIRED_TEXT=selftest_pass_check|selftest_pass_second
    -P ${expect_exit_script})

add_test(NAME harness_selftest_case_filter
  COMMAND ${CMAKE_COMMAND}
    -DEXE=$<TARGET_FILE:gusworld_harness_selftest>
    -DARGS_TEXT=--case\ selftest_pass_check
    -DEXPECT_RC=0
    -DREQUIRED_TEXT=[\ PASS\ ]\ selftest_pass_check|gusworld\ tests:\ 1\ run,\ 0\ failed
    -P ${expect_exit_script})

add_test(NAME harness_selftest_unknown_case_fails
  COMMAND ${CMAKE_COMMAND}
    -DEXE=$<TARGET_FILE:gusworld_harness_selftest>
    -DARGS_TEXT=--case\ no_such_case
    -DEXPECT_RC=2
    -DREQUIRED_TEXT=no\ such\ case:\ no_such_case
    -P ${expect_exit_script})

add_test(NAME harness_selftest_usage_error_fails
  COMMAND ${CMAKE_COMMAND}
    -DEXE=$<TARGET_FILE:gusworld_harness_selftest>
    -DARGS_TEXT=--bogus
    -DEXPECT_RC=2
    -DREQUIRED_TEXT=usage:
    -P ${expect_exit_script})

add_executable(gusworld_core_tests
  harness/main.cpp
  core/test_error_code.cpp
  core/test_error.cpp
  core/test_result.cpp
  core/test_strong_id.cpp)
target_link_libraries(gusworld_core_tests PRIVATE gusworld_test_harness gusworld_core)
gusworld_apply_compile_options(gusworld_core_tests)

add_test(NAME core_tests
  COMMAND gusworld_core_tests)

add_test(NAME harness_selftest_red_is_detected
  COMMAND ${CMAKE_COMMAND}
    -DEXE=$<TARGET_FILE:gusworld_harness_selftest_red>
    -DEXPECT_RC=1
    -DREQUIRED_TEXT=CHECK\ failed:\ selftest_two\ ==\ 1|[\ FAIL\ ]\ selftest_red_check|[\ FAIL\ ]\ selftest_red_std_exception|unexpected\ std::exception:\ selftest|[\ FAIL\ ]\ selftest_red_foreign_throw|unexpected\ exception\ of\ a\ non-std\ type|[\ PASS\ ]\ selftest_red_then_pass|gusworld\ tests:\ 4\ run,\ 3\ failed
    -P ${expect_exit_script})

add_test(NAME harness_selftest_empty_registry_fails
  COMMAND ${CMAKE_COMMAND}
    -DEXE=$<TARGET_FILE:gusworld_harness_selftest_empty>
    -DEXPECT_RC=2
    -DREQUIRED_TEXT=no\ test\ case\ registered
    -P ${expect_exit_script})

# Warnings-as-errors gate (GW-19 portao 1), proved on a fixture with deliberate
# warnings. Registered only when GUSWORLD_WERROR is ON, because only then is the
# red case a fact to expect: with the switch OFF it could never pass. Each case
# builds in its own directory, so the two sub-builds cannot contaminate each other.
#
# Diagnostic needles were measured on neither compiler here (GW-35: nothing runs
# in this session). GCC prints "error: unused parameter 'x' [-Werror=unused-parameter]"
# and Clang prints "error: unused parameter 'x' [-Werror,-Wunused-parameter]", so
# "error: unused parameter" and "[-Werror" are the same text on both.
# Measured: run 38314514045 (Fedora GCC) and run 44737723604 (all entries).
# MSVC prints "warning C4100" for the unused parameter, and with /WX it adds
# "error C2220" for the promoted warning.
# Measured on the Windows job of run 44737723604.
#
# Declared limits of this gate:
#   - The sub-build uses the default generator of its platform, not the parent's (no
#     -G is passed). Without the build tool it needs, the needles go missing and the
#     red case fails loudly; it never turns green by mistake.
#   - The gate proves gusworld_apply_compile_options, not that every target calls it.
#     Today every target of the tree calls it. A review that adds a target checks the
#     call on that target, because no test catches a target that skips it.
if(GUSWORLD_WERROR)
  set(werror_fixture_dir ${CMAKE_CURRENT_SOURCE_DIR}/fixtures/werror)
  set(expect_build_script ${CMAKE_CURRENT_SOURCE_DIR}/cmake/expect_build.cmake)

  # REQUIRED_TEXT separates needles with "|", and expect_build.cmake demands ALL of
  # them, so the MSVC red case needs both C4100 and C2220 in the output.
  # The MSVC sub-build gets no CXX_COMPILER: the Visual Studio generator picks its
  # own compiler, and the root build does the same (the Windows job sets no CXX).
  if(MSVC)
    set(werror_red_text "C4100|C2220")
    set(werror_control_text "warning C4100")
    set(werror_cxx_compiler "")
  else()
    set(werror_red_text "error: unused parameter|[-Werror")
    set(werror_control_text "warning: unused parameter")
    set(werror_cxx_compiler "${CMAKE_CXX_COMPILER}")
  endif()

  # Red: the same source must fail, and fail because a warning was promoted.
  add_test(NAME werror_gate_red_fails_on_warning
    COMMAND ${CMAKE_COMMAND}
      -DSOURCE_DIR=${werror_fixture_dir}
      -DBUILD_DIR=${CMAKE_CURRENT_BINARY_DIR}/werror_red
      -DWERROR=ON
      -DEXPECT_OK=FALSE
      -DCXX_COMPILER=${werror_cxx_compiler}
      -DREQUIRED_TEXT=${werror_red_text}
      -P ${expect_build_script})

  # Control: the same source with the switch OFF must pass, and must still
  # print the warning. Without it, a red could be blamed on a fixture that never compiled.
  add_test(NAME werror_gate_control_passes_without_werror
    COMMAND ${CMAKE_COMMAND}
      -DSOURCE_DIR=${werror_fixture_dir}
      -DBUILD_DIR=${CMAKE_CURRENT_BINARY_DIR}/werror_control
      -DWERROR=OFF
      -DEXPECT_OK=TRUE
      -DCXX_COMPILER=${werror_cxx_compiler}
      -DREQUIRED_TEXT=${werror_control_text}
      -P ${expect_build_script})

  # Guard self-test (L-36: a trap is born proved red). The guard must refuse a
  # BUILD_DIR equal to SOURCE_DIR before any deletion. The probe is a scratch
  # directory in the build tree, never a source path, so a guard that failed to
  # refuse would delete only scratch. Run through expect_exit.cmake: the refusal
  # exits 1 and prints the reason.
  file(MAKE_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}/werror_guard_probe)
  add_test(NAME werror_guard_refuses_build_equal_source
    COMMAND ${CMAKE_COMMAND}
      -DEXE=${CMAKE_COMMAND}
      -DARGS_TEXT=-DSOURCE_DIR=${CMAKE_CURRENT_BINARY_DIR}/werror_guard_probe\ -DBUILD_DIR=${CMAKE_CURRENT_BINARY_DIR}/werror_guard_probe\ -DWERROR=ON\ -DEXPECT_OK=FALSE\ -P\ ${expect_build_script}
      -DEXPECT_RC=1
      -DREQUIRED_TEXT=refuses\ BUILD_DIR\ equal\ to\ SOURCE_DIR
      -P ${expect_exit_script})
endif()

# Sanitizer gate (GW-19 portao 2), proved on three fixtures, one deliberate defect each.
# Off by default: a plain configure must never build a defective program. Only the
# sanitizers job turns it on, together with the sanitizer flags in CMAKE_CXX_FLAGS.
#
# Each red case names the exit code it expects and the text the sanitizer prints.
# The codes come from sanitizers.yml: ASAN_OPTIONS exitcode=55 and UBSAN_OPTIONS
# exitcode=89. Text is required too, because a crash by another cause must not pass.
option(GUSWORLD_SANITIZER_FIXTURES "Build the deliberate-defect fixtures of the sanitizer gate" OFF)

if(GUSWORLD_SANITIZER_FIXTURES)
  add_subdirectory(fixtures/sanitizers)

  add_test(NAME sanitizer_heap_buffer_overflow_is_detected
    COMMAND ${CMAKE_COMMAND}
      -DEXE=$<TARGET_FILE:gusworld_sanitizer_fixture_heap_buffer_overflow>
      -DEXPECT_RC=55
      -DREQUIRED_TEXT=ERROR:\ AddressSanitizer:\ heap-buffer-overflow
      -P ${expect_exit_script})

  # Undefined behavior: without -fno-sanitize-recover=all this case exits 0.
  add_test(NAME sanitizer_signed_overflow_is_detected
    COMMAND ${CMAKE_COMMAND}
      -DEXE=$<TARGET_FILE:gusworld_sanitizer_fixture_signed_overflow>
      -DEXPECT_RC=89
      -DREQUIRED_TEXT=runtime\ error:\ signed\ integer\ overflow
      -P ${expect_exit_script})

  # The leak code 55 was measured on CI, not inferred: run 38316074878 (2026-10-12)
  # printed exit code 55 for the leak fixture. If that code ever changes, this
  # assertion is the red that denounces it.
  add_test(NAME sanitizer_leak_is_detected
    COMMAND ${CMAKE_COMMAND}
      -DEXE=$<TARGET_FILE:gusworld_sanitizer_fixture_leak>
      -DEXPECT_RC=55
      -DREQUIRED_TEXT=ERROR:\ LeakSanitizer:\ detected\ memory\ leaks
      -P ${expect_exit_script})
endif()
