// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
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

// Neutral fixture ids (GW-13): no canon name or value, only raw numbers.
cnt::scannable_kind_id kind_id(std::uint64_t raw) {
    return cnt::scannable_kind_id::from_raw(raw).value();
}

// Kind 1 is interactive, kind 2 is not. Each one carries its own silhouette and state,
// so a rule that answers with the other kind's fields fails the checks below.
cnt::investigation_catalog make_catalog() {
    cnt::investigation_catalog catalog;
    catalog.kinds.emplace(kind_id(1), cnt::scannable_kind{true,
                                                          cnt::silhouette_id::from_raw(1).value(),
                                                          cnt::object_state_id::from_raw(1).value(),
                                                          {}});
    catalog.kinds.emplace(kind_id(2), cnt::scannable_kind{false,
                                                          cnt::silhouette_id::from_raw(2).value(),
                                                          cnt::object_state_id::from_raw(3).value(),
                                                          {}});
    return catalog;
}

} // namespace

// An interactive kind answers with interactive true, and a non-interactive one with false.
// A rule that always said true would pass the first check and fail the second.
GUSWORLD_TEST(read_interactive_object_reports_interactive) {
    const auto catalog = make_catalog();
    const auto result = dom::apply_command({}, dom::read_object{kind_id(1)}, catalog);
    GUSWORLD_CHECK(result.events.size() == 1U);
    const auto *observed = std::get_if<dom::object_observed>(&result.events.front());
    GUSWORLD_CHECK(observed != nullptr);
    GUSWORLD_CHECK(observed->interactive);
}

GUSWORLD_TEST(read_non_interactive_object_reports_not_interactive) {
    const auto catalog = make_catalog();
    const auto result = dom::apply_command({}, dom::read_object{kind_id(2)}, catalog);
    GUSWORLD_CHECK(result.events.size() == 1U);
    const auto *observed = std::get_if<dom::object_observed>(&result.events.front());
    GUSWORLD_CHECK(observed != nullptr);
    GUSWORLD_CHECK(!observed->interactive);
}

// With two kinds in the catalog, the event carries the fields of the kind asked for.
// A rule that read the first entry of the map would fail on the second kind.
GUSWORLD_TEST(read_returns_the_fields_of_the_requested_kind) {
    const auto catalog = make_catalog();
    const auto result = dom::apply_command({}, dom::read_object{kind_id(2)}, catalog);
    GUSWORLD_CHECK(result.events.size() == 1U);
    const auto *observed = std::get_if<dom::object_observed>(&result.events.front());
    GUSWORLD_CHECK(observed != nullptr);
    GUSWORLD_CHECK(observed->kind == kind_id(2));
    GUSWORLD_CHECK(observed->silhouette == cnt::silhouette_id::from_raw(2).value());
    GUSWORLD_CHECK(observed->state == cnt::object_state_id::from_raw(3).value());
}

// A kind outside the catalog yields one refusal, and the state comes back equal to the input.
GUSWORLD_TEST(read_unknown_object_is_refused_with_state_unchanged) {
    const auto catalog = make_catalog();
    const dom::investigation_state before{};
    const auto result = dom::apply_command(before, dom::read_object{kind_id(99)}, catalog);
    GUSWORLD_CHECK(result.events.size() == 1U);
    const auto *refused = std::get_if<dom::command_refused>(&result.events.front());
    GUSWORLD_CHECK(refused != nullptr);
    GUSWORLD_CHECK(refused->reason == dom::refusal_reason::unknown_object);
    GUSWORLD_CHECK(result.state == before);
}

// The refusal reason has explicit values from 1, and the count is checked statically.
static_assert(static_cast<std::uint8_t>(dom::refusal_reason::unknown_object) == 1U);
static_assert(dom::refusal_reason_count == 1U);
