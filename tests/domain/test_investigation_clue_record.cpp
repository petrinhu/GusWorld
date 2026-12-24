// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#include <gusworld/content/clue_datum.hpp>
#include <gusworld/content/corruption_kind_id.hpp>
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

#include <cstddef>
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

cnt::landmark_id landmark(std::uint64_t raw) { return cnt::landmark_id::from_raw(raw).value(); }

cnt::corruption_kind_id corruption(std::uint64_t raw) {
    return cnt::corruption_kind_id::from_raw(raw).value();
}

cnt::scannable_kind make_kind(std::vector<cnt::clue_datum> clues) {
    return cnt::scannable_kind{true, cnt::silhouette_id::from_raw(1).value(),
                               cnt::object_state_id::from_raw(1).value(), std::move(clues)};
}

// Kind 1 gives two clue data (one list, two data), kind 2 gives one, kind 3 gives none.
cnt::investigation_catalog make_catalog() {
    cnt::investigation_catalog catalog;
    catalog.kinds.emplace(kind_id(1),
                          make_kind({cnt::signal_hour{1, 2}, cnt::signal_direction{landmark(2)}}));
    catalog.kinds.emplace(kind_id(2), make_kind({cnt::corruption_reading{corruption(3)}}));
    catalog.kinds.emplace(kind_id(3), make_kind({}));
    return catalog;
}

std::size_t count_clue_recorded(const std::vector<dom::investigation_event> &events) {
    std::size_t count = 0;
    for (const auto &event : events) {
        if (std::holds_alternative<dom::clue_recorded>(event)) {
            ++count;
        }
    }
    return count;
}

} // namespace

// The toward field of a direction is a landmark id, never a cardinal enum or a bare integer.
static_assert(std::is_same_v<decltype(cnt::signal_direction::toward), cnt::landmark_id>);

// Read A, then B, then A again: the record holds [A, B] in the order of first reading,
// and only two clue_recorded events exist. A rule that recorded the re-reading would make
// three records; one that reversed the order would put B before A.
GUSWORLD_TEST(reading_records_each_kind_once_in_first_reading_order) {
    const auto catalog = make_catalog();
    auto first = dom::apply_command({}, dom::read_object{kind_id(1)}, catalog);
    auto second = dom::apply_command(std::move(first.state), dom::read_object{kind_id(2)}, catalog);
    auto third = dom::apply_command(std::move(second.state), dom::read_object{kind_id(1)}, catalog);

    GUSWORLD_CHECK(third.state.record.size() == 2U);
    GUSWORLD_CHECK(third.state.record[0].source == dom::clue_source{kind_id(1)});
    GUSWORLD_CHECK(third.state.record[1].source == dom::clue_source{kind_id(2)});
    GUSWORLD_CHECK(count_clue_recorded(first.events) + count_clue_recorded(second.events) +
                       count_clue_recorded(third.events) ==
                   2U);
}

// A re-reading only observes: it yields object_observed and no clue_recorded.
GUSWORLD_TEST(rereading_only_observes_and_records_nothing_new) {
    const auto catalog = make_catalog();
    const auto first = dom::apply_command({}, dom::read_object{kind_id(1)}, catalog);
    const auto again = dom::apply_command(first.state, dom::read_object{kind_id(1)}, catalog);

    GUSWORLD_CHECK(again.state == first.state);
    GUSWORLD_CHECK(again.events.size() == 1U);
    GUSWORLD_CHECK(std::holds_alternative<dom::object_observed>(again.events.front()));
}

// An object with no clues is observed, but it adds no entry to the record.
GUSWORLD_TEST(object_without_clues_adds_no_record_entry) {
    const auto catalog = make_catalog();
    const auto result = dom::apply_command({}, dom::read_object{kind_id(3)}, catalog);

    GUSWORLD_CHECK(result.state.record.empty());
    GUSWORLD_CHECK(result.events.size() == 1U);
    GUSWORLD_CHECK(std::holds_alternative<dom::object_observed>(result.events.front()));
}

// The entry carries the clue data of the catalog, in catalog order, not a reference to it.
GUSWORLD_TEST(record_entry_carries_the_clue_data_of_the_kind) {
    const auto catalog = make_catalog();
    const auto result = dom::apply_command({}, dom::read_object{kind_id(1)}, catalog);

    GUSWORLD_CHECK(result.state.record.size() == 1U);
    const std::vector<cnt::clue_datum> expected{cnt::signal_hour{1, 2},
                                                cnt::signal_direction{landmark(2)}};
    GUSWORLD_CHECK(result.state.record.front().data == expected);
}

// A refused read leaves a non-empty record exactly as it was.
GUSWORLD_TEST(refused_read_keeps_a_filled_record_unchanged) {
    const auto catalog = make_catalog();
    const auto filled = dom::apply_command({}, dom::read_object{kind_id(1)}, catalog);
    const auto refused = dom::apply_command(filled.state, dom::read_object{kind_id(99)}, catalog);

    GUSWORLD_CHECK(refused.state == filled.state);
    GUSWORLD_CHECK(refused.state.record.size() == 1U);
}
