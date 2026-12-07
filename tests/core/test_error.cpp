// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#include <gusworld/core/error.hpp>

#include "check.hpp"
#include "test_registry.hpp"

#include <cstdint>
#include <type_traits>

using gusworld::core::error;
using gusworld::core::error_code;

// A failure is passed by value through every layer, so a throwing copy would
// turn an error return into an exception path.
static_assert(std::is_nothrow_copy_constructible_v<error>);

// The two errors are built on different lines on purpose: if equality read the
// origin, these would differ and the case would fail.
GUSWORLD_TEST(error_equality_ignores_origin) {
    const error first{error_code::invalid_id};
    const error second{error_code::invalid_id};
    GUSWORLD_CHECK(first == second);
}

GUSWORLD_TEST(error_exposes_its_code) {
    const error e{error_code::invalid_id};
    GUSWORLD_CHECK(e.code == error_code::invalid_id);
}

// The default argument must capture the call site, not a line inside the header.
GUSWORLD_TEST(error_where_is_the_construction_line) {
    const error e{error_code::invalid_id};
    GUSWORLD_CHECK(e.where.line() == static_cast<std::uint_least32_t>(__LINE__ - 1));
}

// Two different codes must not compare equal: an equality that always answered
// "equal" would still pass the equality case above.
GUSWORLD_TEST(error_with_different_code_is_not_equal) {
    const error known{error_code::invalid_id};
    const error other{static_cast<error_code>(2)};
    GUSWORLD_CHECK(!(known == other));
    GUSWORLD_CHECK(known != other);
}

// The stored code is the one given, even a value outside the named list.
GUSWORLD_TEST(error_keeps_an_unnamed_code) {
    const error e{static_cast<error_code>(2)};
    GUSWORLD_CHECK(e.code == static_cast<error_code>(2));
}
