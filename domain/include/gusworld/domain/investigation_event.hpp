// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#pragma once

#include <gusworld/content/card_id.hpp>
#include <gusworld/content/object_state_id.hpp>
#include <gusworld/content/scannable_kind.hpp>
#include <gusworld/content/silhouette_id.hpp>
#include <gusworld/domain/clue_entry.hpp>

#include <cstddef>
#include <cstdint>
#include <variant>

namespace gusworld::domain {

// Why a command was refused. Explicit values from 1, because the replay stores them (ADR-028,
// point 7). A refusal is an event, and it carries an id, never a text (GW-39).
enum class refusal_reason : std::uint8_t {
    unknown_object = 1,
    unknown_deduction = 2,
    deduction_already_solved = 3,
    unknown_card = 4,
};

// Derived from the last enumerator, so a reason appended later moves the count. The values
// are explicit and contiguous from 1; the test pins the count, which is the tripwire.
inline constexpr std::size_t refusal_reason_count =
    static_cast<std::size_t>(refusal_reason::unknown_card);

// The scan shows what the catalog declares for the kind: interactive, silhouette and state.
struct object_observed {
    content::scannable_kind_id kind;
    bool interactive{false};
    content::silhouette_id silhouette;
    content::object_state_id state;
    friend bool operator==(const object_observed &, const object_observed &) = default;
};

// A refused command leaves the state as it was, and this event says why.
struct command_refused {
    refusal_reason reason{refusal_reason::unknown_object};
    friend bool operator==(const command_refused &, const command_refused &) = default;
};

// The first reading of a kind with clues adds one line to the record.
struct clue_recorded {
    clue_source source;
    friend bool operator==(const clue_recorded &, const clue_recorded &) = default;
};

// The right answer solves the deduction, and the deduction is now marked as solved.
struct deduction_solved {
    content::deduction_id deduction;
    friend bool operator==(const deduction_solved &, const deduction_solved &) = default;
};

// A wrong answer carries no hint: the event names the deduction and nothing about the answer
// (GW-38).
struct answer_rejected {
    content::deduction_id deduction;
    friend bool operator==(const answer_rejected &, const answer_rejected &) = default;
};

// The card was tested. It says nothing about the result beyond the record line it may add.
struct card_tested {
    content::card_id card;
    friend bool operator==(const card_tested &, const card_tested &) = default;
};

using investigation_event = std::variant<object_observed, command_refused, clue_recorded,
                                         deduction_solved, answer_rejected, card_tested>;

} // namespace gusworld::domain
