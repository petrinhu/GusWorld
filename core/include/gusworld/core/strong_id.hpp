// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#pragma once

#include <gusworld/core/error.hpp>
#include <gusworld/core/error_code.hpp>
#include <gusworld/core/result.hpp>

#include <compare>
#include <cstdint>
#include <expected>
#include <source_location>

namespace gusworld::core {

// The id of one kind of thing, named by Tag: the compiler refuses a card id where an
// enemy id is expected. Zero is the invalid id and the value of a default-built one,
// so a zeroed POCO holds no valid id. There is no arithmetic, because an id names a
// thing and is not a quantity. There is no std::hash on purpose: iterating an
// unordered container follows an implementation-defined order that breaks
// deterministic replay (GW-17). Use std::map or std::set, ordered by the id itself.
template <typename Tag> class strong_id {
  public:
    constexpr strong_id() noexcept = default;

    // The only way to a non-zero id. The default argument is evaluated at the
    // caller, so the error names the line that asked for the id.
    [[nodiscard]] static result<strong_id>
    from_raw(std::uint64_t value,
             std::source_location at = std::source_location::current()) noexcept {
        if (value == invalid_raw) {
            return std::unexpected{error{error_code::invalid_id, at}};
        }
        return strong_id{value};
    }

    [[nodiscard]] constexpr std::uint64_t raw() const noexcept { return raw_value; }

    friend constexpr auto operator<=>(const strong_id &, const strong_id &) noexcept = default;

  private:
    static constexpr std::uint64_t invalid_raw = 0;

    constexpr explicit strong_id(std::uint64_t value) noexcept : raw_value{value} {}

    std::uint64_t raw_value{invalid_raw};
};

} // namespace gusworld::core
