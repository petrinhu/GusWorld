// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#pragma once

#include <gusworld/content/card_id.hpp>
#include <gusworld/content/clue_datum.hpp>

#include <vector>

namespace gusworld::content {

// What testing a card gives the investigation: the clue data of the test. The card has no
// target; its result is a datum of the deduction (onboarding-vs.md, section 2, step 3).
struct card_test {
    card_id card;
    std::vector<clue_datum> clues;
};

} // namespace gusworld::content
