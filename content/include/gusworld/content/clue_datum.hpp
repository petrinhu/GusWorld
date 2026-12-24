// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#pragma once

#include <gusworld/content/corruption_kind_id.hpp>
#include <gusworld/content/landmark_id.hpp>

#include <cstdint>
#include <variant>

namespace gusworld::content {

// One fact a reading gives the player: a clock hour, the direction of a signal, or a
// corruption kind. The player crosses them; the rules never say what they point to (GW-38).
struct signal_hour {
    std::uint8_t hour{0};
    std::uint8_t minute{0};
    friend bool operator==(const signal_hour &, const signal_hour &) = default;
};

struct signal_direction {
    landmark_id toward;
    friend bool operator==(const signal_direction &, const signal_direction &) = default;
};

struct corruption_reading {
    corruption_kind_id kind;
    friend bool operator==(const corruption_reading &, const corruption_reading &) = default;
};

// A closed set of clue kinds (ADR-028, point 1). Each kind of clue is one alternative.
using clue_datum = std::variant<signal_hour, signal_direction, corruption_reading>;

} // namespace gusworld::content
