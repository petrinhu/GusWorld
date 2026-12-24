// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#pragma once

#include <gusworld/core/strong_id.hpp>

namespace gusworld::content {

// A landmark of the neighbourhood: a fixed mark a signal can point to. The direction of a
// signal names a landmark, never a cardinal point (decision of 23/12/2026).
struct landmark_tag {};
using landmark_id = core::strong_id<landmark_tag>;

} // namespace gusworld::content
