// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#include <gusworld/domain/investigation_rules.hpp>

#include <utility>

namespace gusworld::domain {

namespace {

transition_result refuse(investigation_state state, refusal_reason reason) {
    return {std::move(state), {command_refused{reason}}};
}

transition_result handle(investigation_state state, const read_object &command,
                         const content::investigation_catalog &catalog) {
    const auto found = catalog.kinds.find(command.kind);
    if (found == catalog.kinds.end()) {
        return refuse(std::move(state), refusal_reason::unknown_object);
    }
    const content::scannable_kind &kind = found->second;
    return {std::move(state),
            {object_observed{command.kind, kind.interactive, kind.silhouette, kind.state}}};
}

} // namespace

transition_result apply_command(investigation_state state, const investigation_command &command,
                                const content::investigation_catalog &catalog) {
    return std::visit(
        [&](const auto &typed_command) { return handle(std::move(state), typed_command, catalog); },
        command);
}

} // namespace gusworld::domain
