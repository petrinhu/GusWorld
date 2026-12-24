// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#pragma once

#include <gusworld/content/object_state_id.hpp>
#include <gusworld/content/scannable_kind.hpp>
#include <gusworld/content/silhouette_id.hpp>

#include <cstddef>
#include <cstdint>
#include <variant>

namespace gusworld::domain {

// Why a command was refused. Explicit values from 1, because the replay stores them (ADR-028,
// point 7). A refusal is an event, and it carries an id, never a text (GW-39).
enum class refusal_reason : std::uint8_t {
    unknown_object = 1,
};

inline constexpr std::size_t refusal_reason_count = 1;

// The scan shows what the catalog declares for the kind: interactive, silhouette and state.
struct object_observed {
    content::scannable_kind_id kind;
    bool interactive{false};
    content::silhouette_id silhouette;
    content::object_state_id state;
};

// A refused command leaves the state as it was, and this event says why.
struct command_refused {
    refusal_reason reason{refusal_reason::unknown_object};
};

// The first reading of a kind with clues adds one line to the record.
struct clue_recorded {
    content::scannable_kind_id source;
};

using investigation_event = std::variant<object_observed, command_refused, clue_recorded>;

} // namespace gusworld::domain
