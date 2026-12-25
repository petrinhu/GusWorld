# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
# Second layer of the spine. Links only downward, to core.
add_library(gusworld_content)

target_sources(gusworld_content PRIVATE layer.cpp)
target_include_directories(gusworld_content PUBLIC ${CMAKE_CURRENT_SOURCE_DIR}/include)
target_link_libraries(gusworld_content PUBLIC gusworld_core)

gusworld_apply_compile_options(gusworld_content)
