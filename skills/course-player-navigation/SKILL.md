---
name: course-player-navigation
description: Diagnose stuck Next buttons, unvisited cards, media gates, and missing completion records in an LMS or SCORM course player. Use for accessible learner-directed navigation and transcript verification.
---
# Course player navigation

Help the learner operate the **assigned version** through ordinary controls. Keep a clear distinction between a lesson ending and an enrollment being recorded as complete. This is not a course-answering service or an LMS administration tool.

## Inputs

- The assignment the learner wants, its visible version and whether the task is read-only or includes navigation. Start from the signed-in learning dashboard. If login expires, hand off to the supported secure sign-in surface. Do not request secrets in conversation.
- What the learner last saw and which input method works for them. A remote learner can direct a choice by its label; they need not aim a pointer or take a screenshot.

## Output

Report the **assignment status**, the evidence surface (player or transcript), any score actually shown and the next action. Use `completed`, `player finished; record pending`, `needs learner input`, `blocked`, or `in progress`. These are report labels, not replacements for the LMS's own wording.

## Process

1. **Match the assignment.** Compare title, version, assigned status and enrollment detail. A withdrawn predecessor is not the current task. A catalog entry or voluntary retake is not proof of assignment. If multiple active matches remain, ask before launch; opening an assessment may spend an attempt.
2. **Bind one player to one enrollment.** Keep the launcher open. Record a temporary page reference, not its signed address. When a player opens, use its heading or accessibility tree to confirm it belongs to this assignment. If the tab or frame is replaced, resolve it again before input. Never send a click to whichever tab is currently frontmost by accident.
3. **Classify before acting.** Use the ordered [decision table](references/decision-table.md). Work inside the topmost visible dialog first. Otherwise distinguish: unanswered learner input, submitted feedback, required reveal, active media, explicit timer, enabled navigation, or unknown state. Do not assume all of these exist on every page.
4. **Take one action and demand one observable effect.** Record the semantic state before input. Click a single actionable control using the browser's native interaction or accessible keyboard action. Wait for its specific postcondition: a dialog closed, card expanded, branch changed, heading advanced or record updated. Re-query after rendering. A click command succeeding proves only that input was sent.
5. **Prefer condition waits to sleeping.** Observe a timer, a media transition or an enabled button rather than spending a fixed interval on every slide. Use the player's visible speed selector if desired and allowed; once a required video is running, do not restart it after every observation. Optional material is not a prerequisite unless the player says so. Never advance the media clock, fake attendance or edit completion data.
6. **Stop loops by state, not by click count.** If the same action on the same semantic state produces no change twice, stop taking that action. Reinspect obstruction, frame, guide text and input state. Budget waiting separately from retries; playing media is progress even if the heading stays constant. See [recovery recipes](references/recovery.md).
7. **Keep the learner in control.** Present the actual visible question or decision privately. On request, explain the lesson or activate the learner's chosen option once. Verify selection before Submit; on a multi-select, read back the entire selection. Stop at a signature or personal attestation for the learner to complete. Do not build or reuse answer keys.
8. **Close the right layer.** Use the visible Finish control if offered; read the destination. If it is a module hub, look for remaining required modules or the documented exit. If the wrapper still asks to save, use the visible enabled control, not a hidden duplicate. Never substitute a browser-tab close for a player save without evidence.
9. **Read back the exact enrollment.** Refresh the assigned record, not the finished player. Retry a bounded number of reads for delayed recording. If the status remains active, report it as pending; do not start another attempt to force it. The [evidence guide](references/evidence.md) gives worked examples.

## Worked example

The player says “Review the panels”; two panels are open, Next is visible but disabled. Read each panel’s expanded or visited indicator. Open only the remaining required panel and check whether Next enables. If it does, activate Next once and verify a new heading. If it does not, look for an embedded activity in that panel. Do not close and reopen the two visited panels simply because they are visible.

## Practice

For a read-only inventory, evaluate [scripts/inspect-controls.js](scripts/inspect-controls.js) in the authorized lesson frame. It returns counts and media states without collecting text or field values. Layout visibility is not proof of clickability: confirm the intended control in the accessibility tree.

[scripts/decide.py](scripts/decide.py) accepts a JSON snapshot on stdin and returns a proposed action without touching the browser. Use it to check a diagnosis, not as the source of observations. The [decision table](references/decision-table.md) defines the input vocabulary and priorities.
