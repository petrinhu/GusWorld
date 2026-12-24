// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#pragma once

#include <gusworld/content/clue_datum.hpp>
#include <gusworld/content/object_state_id.hpp>
#include <gusworld/content/silhouette_id.hpp>
#include <gusworld/core/strong_id.hpp>

#include <vector>

namespace gusworld::content {

// The key of one kind of scannable object. A kind is a catalog entry, never a per-instance
// id: the instance identity belongs to the map (MA4, MA5), not to the rules (T1).
struct scannable_kind_tag {};
using scannable_kind_id = core::strong_id<scannable_kind_tag>;

// What a scan shows about a kind. Read-only data from the catalog. It carries no answer
// and no method (GW-38): a scan reports the observable state of the world only.
struct scannable_kind {
    bool interactive{false};
    silhouette_id silhouette;
    object_state_id state;
    // The clues a reading of this kind gives, in the order the catalog lists them.
    std::vector<clue_datum> clues;
};

} // namespace gusworld::content
