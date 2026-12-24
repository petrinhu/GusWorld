// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#pragma once

#include <gusworld/content/scannable_kind.hpp>

#include <variant>

namespace gusworld::domain {

// The player asks to read an object with the scan. Reading is a command, so the rule
// alone decides what the reading gives (T2 leaves the trigger to the screen and the map).
struct read_object {
    content::scannable_kind_id kind;
};

// A closed set of commands (ADR-028, point 1). Each new command is a new alternative here.
using investigation_command = std::variant<read_object>;

} // namespace gusworld::domain
