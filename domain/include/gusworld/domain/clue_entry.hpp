// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#pragma once

#include <gusworld/content/card_id.hpp>
#include <gusworld/content/clue_datum.hpp>
#include <gusworld/content/scannable_kind.hpp>

#include <variant>
#include <vector>

namespace gusworld::domain {

// Where a line of the record comes from: a kind read with the scan, or a card tested.
using clue_source = std::variant<content::scannable_kind_id, content::card_id>;

// One line of the clue record: the kind that gave the clues and the clues it gave. The record
// keeps the order of the first reading, and a re-reading never adds a second line (T3).
struct clue_entry {
    clue_source source;
    std::vector<content::clue_datum> data;
    friend bool operator==(const clue_entry &, const clue_entry &) = default;
};

} // namespace gusworld::domain
