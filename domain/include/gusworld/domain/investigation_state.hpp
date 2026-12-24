// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#pragma once

#include <gusworld/content/deduction.hpp>
#include <gusworld/domain/clue_entry.hpp>

#include <set>
#include <vector>

namespace gusworld::domain {

// The state of the investigation, passed and returned by value (ADR-028, point 3). It is a
// POCO left visible on purpose (GW-17): it is the save format and the replay contract.
struct investigation_state {
    std::vector<clue_entry> record;
    std::set<content::deduction_id> solved_deductions;
    friend bool operator==(const investigation_state &, const investigation_state &) = default;
};

} // namespace gusworld::domain
