// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#pragma once

#include <gusworld/core/error.hpp>

#include <expected>

namespace gusworld::core {

// A rule returns its failure instead of throwing it (ADR-027, GW-17): the error is
// part of the return value, not of the control flow. Two aliases, no new type.
template <typename T> using result = std::expected<T, error>;

// The result of an operation that has nothing to return besides success or failure.
using status = std::expected<void, error>;

} // namespace gusworld::core
