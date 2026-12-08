// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#include <gusworld/core/error.hpp>
#include <gusworld/core/result.hpp>

#include <expected>
#include <type_traits>

using gusworld::core::error;
using gusworld::core::result;
using gusworld::core::status;

// ADR-027 fixes both aliases to std::expected carrying the core error. A home-made
// result type, or an alias over error_code instead of error, fails here at compile time.
static_assert(std::is_same_v<result<int>, std::expected<int, error>>);
static_assert(std::is_same_v<status, std::expected<void, error>>);
