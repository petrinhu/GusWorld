// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#pragma once

#include <gusworld/core/strong_id.hpp>

namespace gusworld::content {

// The silhouette a scan shows for an object. Only its id: the art lives outside the rules.
struct silhouette_tag {};
using silhouette_id = core::strong_id<silhouette_tag>;

} // namespace gusworld::content
