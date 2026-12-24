// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#pragma once

#include <gusworld/core/strong_id.hpp>

namespace gusworld::content {

// The kind of corruption a reading reports. Only its id: the name is content.
struct corruption_kind_tag {};
using corruption_kind_id = core::strong_id<corruption_kind_tag>;

} // namespace gusworld::content
