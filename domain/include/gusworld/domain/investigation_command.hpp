// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#pragma once

#include <gusworld/content/card_id.hpp>
#include <gusworld/content/deduction.hpp>
#include <gusworld/content/scannable_kind.hpp>

#include <variant>

namespace gusworld::domain {

// The player asks to read an object with the scan. Reading is a command, so the rule
// alone decides what the reading gives (T2 leaves the trigger to the screen and the map).
struct read_object {
    content::scannable_kind_id kind;
};

// The player gives an answer to a deduction. The command names no target: the answer is the
// whole question (GW-38).
struct submit_answer {
    content::deduction_id deduction;
    content::answer_id answer;
};

// Testing a card is a command with no target field (GW-38, MA1 slice 4).
struct test_card {
    content::card_id card;
};

// A closed set of commands (ADR-028, point 1). Each new command is a new alternative here.
using investigation_command = std::variant<read_object, submit_answer, test_card>;

} // namespace gusworld::domain
