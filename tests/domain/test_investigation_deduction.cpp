// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#include <gusworld/content/deduction.hpp>
#include <gusworld/content/investigation_catalog.hpp>
#include <gusworld/content/object_state_id.hpp>
#include <gusworld/content/scannable_kind.hpp>
#include <gusworld/content/silhouette_id.hpp>
#include <gusworld/domain/investigation_command.hpp>
#include <gusworld/domain/investigation_event.hpp>
#include <gusworld/domain/investigation_rules.hpp>
#include <gusworld/domain/investigation_state.hpp>

#include "check.hpp"
#include "test_registry.hpp"

#include <cstdint>
#include <variant>

namespace dom = gusworld::domain;
namespace cnt = gusworld::content;

namespace {

cnt::scannable_kind_id kind_id(std::uint64_t raw) {
    return cnt::scannable_kind_id::from_raw(raw).value();
}
cnt::deduction_id deduction_of(std::uint64_t raw) {
    return cnt::deduction_id::from_raw(raw).value();
}
cnt::answer_id answer_of(std::uint64_t raw) { return cnt::answer_id::from_raw(raw).value(); }

// Deduction 1 has the correct answer given by the caller. Kind 1 is a fixture object with
// one clue, so the scan has something to read beside the deduction (GW-38: the scan never
// names the answer, so no kind carries it).
cnt::investigation_catalog make_catalog(std::uint64_t correct_answer_raw) {
    cnt::investigation_catalog catalog;
    catalog.kinds.emplace(kind_id(1), cnt::scannable_kind{true,
                                                          cnt::silhouette_id::from_raw(1).value(),
                                                          cnt::object_state_id::from_raw(1).value(),
                                                          {cnt::signal_hour{1, 2}}});
    catalog.deductions.emplace(deduction_of(1), cnt::deduction{answer_of(correct_answer_raw)});
    return catalog;
}

} // namespace

// The right answer solves the deduction: one deduction_solved, and the deduction is marked.
GUSWORLD_TEST(right_answer_solves_the_deduction) {
    const auto catalog = make_catalog(1);
    const auto result =
        dom::apply_command({}, dom::submit_answer{deduction_of(1), answer_of(1)}, catalog);

    GUSWORLD_CHECK(result.events.size() == 1U);
    const auto *solved = std::get_if<dom::deduction_solved>(&result.events.front());
    GUSWORLD_CHECK(solved != nullptr);
    GUSWORLD_CHECK(solved->deduction == deduction_of(1));
    GUSWORLD_CHECK(result.state.solved_deductions.contains(deduction_of(1)));
}

// Two different wrong answers give the same events and the same state. A rule that said
// "closer" or "colder" would give different events for the two, and fail the equality.
GUSWORLD_TEST(two_wrong_answers_give_identical_events_and_states) {
    const auto catalog = make_catalog(1);
    const auto first =
        dom::apply_command({}, dom::submit_answer{deduction_of(1), answer_of(2)}, catalog);
    const auto second =
        dom::apply_command({}, dom::submit_answer{deduction_of(1), answer_of(3)}, catalog);

    GUSWORLD_CHECK(first.events.size() == 1U);
    GUSWORLD_CHECK(std::holds_alternative<dom::answer_rejected>(first.events.front()));
    GUSWORLD_CHECK(first.events == second.events);
    GUSWORLD_CHECK(first.state == second.state);
    GUSWORLD_CHECK(!first.state.solved_deductions.contains(deduction_of(1)));
}

// A wrong answer does not solve, and a right answer after it still solves.
GUSWORLD_TEST(wrong_answer_then_right_answer_still_solves) {
    const auto catalog = make_catalog(1);
    const auto wrong =
        dom::apply_command({}, dom::submit_answer{deduction_of(1), answer_of(2)}, catalog);
    const auto right =
        dom::apply_command(wrong.state, dom::submit_answer{deduction_of(1), answer_of(1)}, catalog);

    GUSWORLD_CHECK(right.events.size() == 1U);
    GUSWORLD_CHECK(std::holds_alternative<dom::deduction_solved>(right.events.front()));
}

// The scan never reads the answer: changing the correct answer in the catalog changes no
// event and no record produced by read_object over the same kinds. A scan that knew the
// answer would give a different event under the other catalog.
GUSWORLD_TEST(scan_output_does_not_depend_on_the_correct_answer) {
    const auto catalog_a = make_catalog(1);
    const auto catalog_b = make_catalog(2);
    const auto from_a = dom::apply_command({}, dom::read_object{kind_id(1)}, catalog_a);
    const auto from_b = dom::apply_command({}, dom::read_object{kind_id(1)}, catalog_b);

    GUSWORLD_CHECK(from_a.events == from_b.events);
    GUSWORLD_CHECK(from_a.state == from_b.state);

    // The same reading with no deduction in the catalog at all gives the same output too.
    auto without_deductions = make_catalog(1);
    without_deductions.deductions.clear();
    const auto from_none = dom::apply_command({}, dom::read_object{kind_id(1)}, without_deductions);
    GUSWORLD_CHECK(from_a.events == from_none.events);
    GUSWORLD_CHECK(from_a.state == from_none.state);
}

// A second right answer to a solved deduction is refused, with the state unchanged.
GUSWORLD_TEST(second_right_answer_is_refused_with_state_unchanged) {
    const auto catalog = make_catalog(1);
    const auto solved =
        dom::apply_command({}, dom::submit_answer{deduction_of(1), answer_of(1)}, catalog);
    const auto again = dom::apply_command(
        solved.state, dom::submit_answer{deduction_of(1), answer_of(1)}, catalog);

    GUSWORLD_CHECK(again.events.size() == 1U);
    const auto *refused = std::get_if<dom::command_refused>(&again.events.front());
    GUSWORLD_CHECK(refused != nullptr);
    GUSWORLD_CHECK(refused->reason == dom::refusal_reason::deduction_already_solved);
    GUSWORLD_CHECK(again.state == solved.state);
}

// A deduction outside the catalog is refused, with the state unchanged.
GUSWORLD_TEST(unknown_deduction_is_refused_with_state_unchanged) {
    const auto catalog = make_catalog(1);
    const auto before = dom::apply_command({}, dom::read_object{kind_id(1)}, catalog).state;
    const auto result =
        dom::apply_command(before, dom::submit_answer{deduction_of(99), answer_of(1)}, catalog);

    GUSWORLD_CHECK(result.events.size() == 1U);
    const auto *refused = std::get_if<dom::command_refused>(&result.events.front());
    GUSWORLD_CHECK(refused != nullptr);
    GUSWORLD_CHECK(refused->reason == dom::refusal_reason::unknown_deduction);
    GUSWORLD_CHECK(result.state == before);
}

// Explicit values from 1, and the count of the refusal reasons is checked statically.
static_assert(static_cast<std::uint8_t>(dom::refusal_reason::unknown_object) == 1U);
static_assert(static_cast<std::uint8_t>(dom::refusal_reason::unknown_deduction) == 2U);
static_assert(static_cast<std::uint8_t>(dom::refusal_reason::deduction_already_solved) == 3U);
