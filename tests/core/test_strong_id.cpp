// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#include <gusworld/core/strong_id.hpp>

#include "check.hpp"
#include "test_registry.hpp"

#include <cstdint>
#include <functional>
#include <limits>
#include <type_traits>

using gusworld::core::error_code;
using gusworld::core::strong_id;

namespace {
struct card_tag {};
struct enemy_tag {};
} // namespace

using card_id = strong_id<card_tag>;
using enemy_id = strong_id<enemy_tag>;

template <typename T>
concept addable = requires(T a) { a + a; };
template <typename T>
concept incrementable = requires(T a) { ++a; };

// One type per tag: a card id never passes for an enemy id.
static_assert(!std::is_convertible_v<card_id, enemy_id>);
static_assert(!std::is_constructible_v<enemy_id, card_id>);

// No raw path around from_raw: a public constructor would let zero in unchecked.
static_assert(!std::is_constructible_v<card_id, std::uint64_t>);

// An id names a thing; it is not a quantity.
static_assert(!addable<card_id>);
static_assert(!incrementable<card_id>);

// No hash, so no unordered container whose iteration order breaks replay (GW-17).
static_assert(!std::is_default_constructible_v<std::hash<card_id>>);

GUSWORLD_TEST(strong_id_from_raw_zero_is_invalid_id) {
    const auto made = card_id::from_raw(0);
    GUSWORLD_CHECK(!made.has_value());
    GUSWORLD_CHECK(made.error().code == error_code::invalid_id);
}

// The error names the line that asked for the id, not a line inside the header.
GUSWORLD_TEST(strong_id_from_raw_zero_error_names_the_caller) {
    const auto made = card_id::from_raw(0);
    const auto asked_at = static_cast<std::uint_least32_t>(__LINE__ - 1);
    GUSWORLD_CHECK(!made.has_value());
    GUSWORLD_CHECK(made.error().where.line() == asked_at);
}

// One is the edge just above the invalid zero, and the maximum is the far edge.
GUSWORLD_TEST(strong_id_from_raw_keeps_a_valid_value) {
    const auto lowest = card_id::from_raw(1);
    GUSWORLD_CHECK(lowest.has_value());
    GUSWORLD_CHECK(lowest->raw() == 1U);
    const auto highest = card_id::from_raw(std::numeric_limits<std::uint64_t>::max());
    GUSWORLD_CHECK(highest.has_value());
    GUSWORLD_CHECK(highest->raw() == std::numeric_limits<std::uint64_t>::max());
}

// A zeroed POCO holds the invalid id, never a valid one.
GUSWORLD_TEST(strong_id_default_is_the_invalid_zero) {
    const card_id zeroed{};
    GUSWORLD_CHECK(zeroed.raw() == 0U);
}

// Equality and order follow the raw value, so the id can key std::map and std::set.
// A comparison that always answered "equal" fails the second and third checks.
GUSWORLD_TEST(strong_id_compares_by_raw_value) {
    const card_id one = card_id::from_raw(1).value();
    const card_id same = card_id::from_raw(1).value();
    const card_id two = card_id::from_raw(2).value();
    GUSWORLD_CHECK(one == same);
    GUSWORLD_CHECK(one != two);
    GUSWORLD_CHECK(one < two);
    GUSWORLD_CHECK(!(two < one));
}
