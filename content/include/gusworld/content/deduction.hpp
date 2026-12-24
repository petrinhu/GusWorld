// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#pragma once

#include <gusworld/core/strong_id.hpp>

namespace gusworld::content {

// The key of one deduction the player can make from the clue record.
struct deduction_tag {};
using deduction_id = core::strong_id<deduction_tag>;

// The key of one answer the player can give to a deduction. The rules compare ids only:
// the text of an answer is content, and no wrong answer carries a hint (GW-38).
struct answer_tag {};
using answer_id = core::strong_id<answer_tag>;

// A deduction and its one correct answer. The catalog holds the answer; the scan never reads it.
struct deduction {
    answer_id correct_answer;
    friend bool operator==(const deduction &, const deduction &) = default;
};

} // namespace gusworld::content
