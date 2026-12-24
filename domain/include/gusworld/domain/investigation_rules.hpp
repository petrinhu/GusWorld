// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#pragma once

#include <gusworld/content/investigation_catalog.hpp>
#include <gusworld/domain/investigation_command.hpp>
#include <gusworld/domain/investigation_event.hpp>
#include <gusworld/domain/investigation_state.hpp>

#include <vector>

namespace gusworld::domain {

// The transition of the investigation: state and command in, new state and events out
// (GW-17). The catalog comes by const reference, as an explicit parameter (ADR-028, point 4).
struct transition_result {
    investigation_state state;
    std::vector<investigation_event> events;
};

[[nodiscard]] transition_result apply_command(investigation_state state,
                                              const investigation_command &command,
                                              const content::investigation_catalog &catalog);

} // namespace gusworld::domain
