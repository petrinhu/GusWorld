// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#pragma once

#include <gusworld/core/strong_id.hpp>

namespace gusworld::content {

// The state an object shows when scanned (for example, intact or corrupted). Only its id:
// the meaning of each state is content, and the rules never read the word.
struct object_state_tag {};
using object_state_id = core::strong_id<object_state_tag>;

} // namespace gusworld::content
