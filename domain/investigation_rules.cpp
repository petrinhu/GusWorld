// SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
// SPDX-License-Identifier: AGPL-3.0-or-later
#include <gusworld/domain/investigation_rules.hpp>

#include <algorithm>
#include <utility>

namespace gusworld::domain {

namespace {

transition_result refuse(investigation_state state, refusal_reason reason) {
    return {std::move(state), {command_refused{reason}}};
}

bool already_recorded(const investigation_state &state, const clue_source &source) {
    return std::ranges::any_of(
        state.record, [&source](const clue_entry &entry) { return entry.source == source; });
}

// The first time a source with clues is seen, it adds one line and one clue_recorded. Any
// later time, it only observes: the record never repeats a line (T3).
void record_clues_once(transition_result &result, const clue_source &source,
                       const std::vector<content::clue_datum> &clues) {
    if (clues.empty() || already_recorded(result.state, source)) {
        return;
    }
    result.state.record.push_back(clue_entry{source, clues});
    result.events.push_back(clue_recorded{source});
}

transition_result handle(investigation_state state, const read_object &command,
                         const content::investigation_catalog &catalog) {
    const auto found = catalog.kinds.find(command.kind);
    if (found == catalog.kinds.end()) {
        return refuse(std::move(state), refusal_reason::unknown_object);
    }
    const content::scannable_kind &kind = found->second;
    transition_result result{
        std::move(state),
        {object_observed{command.kind, kind.interactive, kind.silhouette, kind.state}}};
    record_clues_once(result, clue_source{command.kind}, kind.clues);
    return result;
}

transition_result handle(investigation_state state, const submit_answer &command,
                         const content::investigation_catalog &catalog) {
    const auto found = catalog.deductions.find(command.deduction);
    if (found == catalog.deductions.end()) {
        return refuse(std::move(state), refusal_reason::unknown_deduction);
    }
    if (state.solved_deductions.contains(command.deduction)) {
        return refuse(std::move(state), refusal_reason::deduction_already_solved);
    }
    // A wrong answer changes nothing and names nothing: the same event for any wrong answer.
    if (found->second.correct_answer != command.answer) {
        return {std::move(state), {answer_rejected{command.deduction}}};
    }
    state.solved_deductions.insert(command.deduction);
    return {std::move(state), {deduction_solved{command.deduction}}};
}

transition_result handle(investigation_state state, const test_card &command,
                         const content::investigation_catalog &catalog) {
    const auto found = catalog.card_tests.find(command.card);
    if (found == catalog.card_tests.end()) {
        return refuse(std::move(state), refusal_reason::unknown_card);
    }
    transition_result result{std::move(state), {card_tested{command.card}}};
    record_clues_once(result, clue_source{command.card}, found->second.clues);
    return result;
}

} // namespace

transition_result apply_command(investigation_state state, const investigation_command &command,
                                const content::investigation_catalog &catalog) {
    return std::visit(
        [&](const auto &typed_command) { return handle(std::move(state), typed_command, catalog); },
        command);
}

} // namespace gusworld::domain
