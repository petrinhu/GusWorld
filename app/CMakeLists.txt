# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
# Fourth layer of the spine. Links only downward, to domain.
add_library(gusworld_app)

target_sources(gusworld_app PRIVATE layer.cpp)
target_link_libraries(gusworld_app PUBLIC gusworld_domain)

gusworld_apply_compile_options(gusworld_app)
