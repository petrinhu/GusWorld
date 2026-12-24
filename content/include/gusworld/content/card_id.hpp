// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#pragma once

#include <gusworld/core/strong_id.hpp>

namespace gusworld::content {

// The key of one card. Only the tag and the alias: the cards of MA3 and D3 reuse it
// without declaring it again.
struct card_tag {};
using card_id = core::strong_id<card_tag>;

} // namespace gusworld::content
