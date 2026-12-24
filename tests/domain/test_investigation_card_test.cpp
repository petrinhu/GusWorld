// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#include <gusworld/content/card_id.hpp>
#include <gusworld/content/card_test.hpp>
#include <gusworld/content/clue_datum.hpp>
#include <gusworld/content/investigation_catalog.hpp>
#include <gusworld/content/landmark_id.hpp>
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
#include <type_traits>
#include <variant>
#include <vector>

namespace dom = gusworld::domain;
namespace cnt = gusworld::content;

namespace {

cnt::scannable_kind_id kind_id(std::uint64_t raw) {
    return cnt::scannable_kind_id::from_raw(raw).value();
}
cnt::card_id card_of(std::uint64_t raw) { return cnt::card_id::from_raw(raw).value(); }
cnt::landmark_id landmark(std::uint64_t raw) { return cnt::landmark_id::from_raw(raw).value(); }

// Card 1 gives one clue, card 2 gives none. Card 99 is not in the catalog.
cnt::investigation_catalog make_catalog() {
    cnt::investigation_catalog catalog;
    catalog.kinds.emplace(kind_id(1), cnt::scannable_kind{true,
                                                          cnt::silhouette_id::from_raw(1).value(),
                                                          cnt::object_state_id::from_raw(1).value(),
                                                          {cnt::signal_hour{1, 2}}});
    catalog.card_tests.emplace(card_of(1),
                               cnt::card_test{card_of(1), {cnt::signal_direction{landmark(2)}}});
    catalog.card_tests.emplace(card_of(2), cnt::card_test{card_of(2), {}});
    return catalog;
}

} // namespace

// The test card has no target field: it is one id, and nothing else can be passed.
static_assert(std::is_aggregate_v<dom::test_card>);
static_assert(!std::is_constructible_v<dom::test_card, cnt::card_id, cnt::scannable_kind_id>);

// A known card gives one card_tested and one record line, carrying the card's clue data.
GUSWORLD_TEST(testing_a_known_card_records_its_clues) {
    const auto catalog = make_catalog();
    const auto result = dom::apply_command({}, dom::test_card{card_of(1)}, catalog);

    GUSWORLD_CHECK(result.events.size() == 2U);
    const auto *tested = std::get_if<dom::card_tested>(&result.events.front());
    GUSWORLD_CHECK(tested != nullptr);
    GUSWORLD_CHECK(tested->card == card_of(1));
    GUSWORLD_CHECK(result.state.record.size() == 1U);
    GUSWORLD_CHECK(result.state.record.front().source == dom::clue_source{card_of(1)});
    const std::vector<cnt::clue_datum> expected{cnt::signal_direction{landmark(2)}};
    GUSWORLD_CHECK(result.state.record.front().data == expected);
}

// The card's line is the same as a kind's line: it follows the first-reading order.
GUSWORLD_TEST(card_line_follows_the_order_of_first_reading) {
    const auto catalog = make_catalog();
    const auto read = dom::apply_command({}, dom::read_object{kind_id(1)}, catalog);
    const auto tested = dom::apply_command(read.state, dom::test_card{card_of(1)}, catalog);

    GUSWORLD_CHECK(tested.state.record.size() == 2U);
    GUSWORLD_CHECK(tested.state.record[0].source == dom::clue_source{kind_id(1)});
    GUSWORLD_CHECK(tested.state.record[1].source == dom::clue_source{card_of(1)});
}

// Testing the same card again adds no line, and produces no clue_recorded.
GUSWORLD_TEST(testing_the_same_card_again_adds_no_line) {
    const auto catalog = make_catalog();
    const auto first = dom::apply_command({}, dom::test_card{card_of(1)}, catalog);
    const auto again = dom::apply_command(first.state, dom::test_card{card_of(1)}, catalog);

    GUSWORLD_CHECK(again.state.record.size() == 1U);
    GUSWORLD_CHECK(again.events.size() == 1U);
    GUSWORLD_CHECK(std::holds_alternative<dom::card_tested>(again.events.front()));
}

// A card with no clues is tested, but it adds no line to the record.
GUSWORLD_TEST(card_without_clues_adds_no_record_line) {
    const auto catalog = make_catalog();
    const auto result = dom::apply_command({}, dom::test_card{card_of(2)}, catalog);

    GUSWORLD_CHECK(result.state.record.empty());
    GUSWORLD_CHECK(result.events.size() == 1U);
    GUSWORLD_CHECK(std::holds_alternative<dom::card_tested>(result.events.front()));
}

// A card outside the catalog is refused, with the state unchanged.
GUSWORLD_TEST(unknown_card_is_refused_with_state_unchanged) {
    const auto catalog = make_catalog();
    const auto before = dom::apply_command({}, dom::read_object{kind_id(1)}, catalog).state;
    const auto result = dom::apply_command(before, dom::test_card{card_of(99)}, catalog);

    GUSWORLD_CHECK(result.events.size() == 1U);
    const auto *refused = std::get_if<dom::command_refused>(&result.events.front());
    GUSWORLD_CHECK(refused != nullptr);
    GUSWORLD_CHECK(refused->reason == dom::refusal_reason::unknown_card);
    GUSWORLD_CHECK(result.state == before);
}

// Tripwire: the count is derived from the last reason. Appending a reason breaks the literal
// below at compile time, so the count is re-checked on purpose. Inserting a reason with an
// explicit value between existing ones is not caught by this check.
static_assert(static_cast<std::uint8_t>(dom::refusal_reason::unknown_card) == 4U);
static_assert(dom::refusal_reason_count == 4U);
