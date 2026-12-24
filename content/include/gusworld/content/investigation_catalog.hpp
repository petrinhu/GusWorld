// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#pragma once

#include <gusworld/content/card_test.hpp>
#include <gusworld/content/deduction.hpp>
#include <gusworld/content/scannable_kind.hpp>

#include <map>

namespace gusworld::content {

// The read-only data the investigation rules consult. It arrives by const reference and is
// never copied per save or per fight (ADR-028, point 4). The sealed loader that fills it is
// E1, outside this slice; the rule tests fill it by hand, which GW-05 allows for rule tests.
struct investigation_catalog {
    std::map<scannable_kind_id, scannable_kind> kinds;
    std::map<deduction_id, deduction> deductions;
    std::map<card_id, card_test> card_tests;
};

} // namespace gusworld::content
