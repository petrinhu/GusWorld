# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
# Third layer of the spine. Links only downward, to content.
add_library(gusworld_domain)

target_sources(gusworld_domain PRIVATE layer.cpp investigation_rules.cpp)
target_include_directories(gusworld_domain PUBLIC ${CMAKE_CURRENT_SOURCE_DIR}/include)
target_link_libraries(gusworld_domain PUBLIC gusworld_content)

gusworld_apply_compile_options(gusworld_domain)
