# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
# Sanitizer fixtures: one executable per deliberate defect, so one proof cannot hide
# another. Only tests/CMakeLists.txt adds this directory, and only when
# GUSWORLD_SANITIZER_FIXTURES is ON.
#
# The sanitizer flags do not come from this file: the sanitizers job passes them in
# CMAKE_CXX_FLAGS. Built without them, these programs run to success, so a plain
# configure must never turn the switch on.

# One call per deliberate defect: the fixture source, its executable and its proof
# are named in one place. expect_exit_script comes from tests/CMakeLists.txt, which
# sets it before adding this directory. The three proof names stay listed, on
# purpose, in tools/ci/sanitizers/judge_inventory.sh: that list is the independent
# expectation the CI checks against, so it is not derived from this file.
function(gusworld_add_sanitizer_proof defect expect_rc required_text)
  set(fixture gusworld_sanitizer_fixture_${defect})
  add_executable(${fixture} ${defect}.cpp)
  gusworld_apply_compile_options(${fixture})
  add_test(NAME sanitizer_${defect}_is_detected
    COMMAND ${CMAKE_COMMAND}
      -DEXE=$<TARGET_FILE:${fixture}>
      -DEXPECT_RC=${expect_rc}
      "-DREQUIRED_TEXT=${required_text}"
      -P ${expect_exit_script})
endfunction()

gusworld_add_sanitizer_proof(heap_buffer_overflow 55
  "ERROR: AddressSanitizer: heap-buffer-overflow")

# Undefined behavior: without -fno-sanitize-recover=all this case exits 0.
gusworld_add_sanitizer_proof(signed_overflow 89
  "runtime error: signed integer overflow")

# The leak code 55 was measured on CI, not inferred: run 38316074878 (2026-10-12)
# printed exit code 55 for the leak fixture. If that code ever changes, this
# assertion is the red that denounces it.
gusworld_add_sanitizer_proof(leak 55
  "ERROR: LeakSanitizer: detected memory leaks")
