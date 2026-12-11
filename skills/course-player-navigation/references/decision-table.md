# Decision table: what should happen next?

Use this table from the top down. The conditions describe **visible, current evidence**, not guesses based on a URL or a vendor name. Once a condition matches, take at most one action, observe its result, then classify again.

| Observed condition | Action | Evidence before the next action |
|---|---|---|
| Sign-in surface replaces the player | Pause for secure authentication | Dashboard returns and identity matches; a redirect alone is insufficient |
| Assignment identity differs or cannot be confirmed | Stop and resolve the enrollment | Same active version, same intended account, same assignment |
| Exact enrollment is complete | Report the LMS wording | Fresh status on the enrollment, not a player message |
| Personal acknowledgement | Handoff | Learner supplies a decision or completes the attestation |
| Same action yielded no semantic change twice | Diagnose, do not click again | A newly identified blocker or a genuinely different actionable control |
| A dialog covers the lesson | Scope all controls to the dialog | Dialog gone or dialog heading changed; do not press Next behind it |
| Unanswered learner decision | Present the visible choices | Learner supplies the intended response before Submit |
| Player finished, record still active | Use documented exit/save, then recheck | Wrapper closed or enrollment status changed; no automatic relaunch |
| Feedback visible and navigation enabled | Advance once | New heading, screen identifier or module position |
| Required card remains unvisited | Open that card, not a previously visited one | Its body becomes visible, visited indicator changes or required counter moves |
| Required clip has not started | Use its visible Play control | Time advances on two observations; a spinner alone is not playback |
| Clip is playing or explicit time requirement remains | Wait for a meaningful event | Clip ends, timer completes or previously unavailable control enables |
| Normal navigation enabled | Activate once | New semantic state; don't interpret animations as a new page |
| None of the above | Inspect, then stop if still unknown | Report the heading and blocker rather than guessing |

### Snapshot contract

`scripts/decide.py` consumes an object of optional boolean facts: `identity_verified`, `record_complete`, `login`, `dialog`, `attestation`, `question`, `answered`, `finished`, `exit_available`, `reveal_pending`, `media_required`, `playing`, `time_gate`, `next_enabled`. Supply `unchanged` as a nonnegative integer counting **failed attempts at the same action in the same state**. An absent identity check defaults to unverified. Invalid types or unknown keys are errors, rather than evidence that a control is absent.

Example: `{"identity_verified":true,"dialog":true,"next_enabled":true}` returns `inspect-dialog`. The enabled button might be on the obscured page. After dismissal, build a fresh snapshot; do not reuse `next_enabled` from the old one.

### Implement the observation loop

Use `(assignment version, page heading, dialog heading, selected/visited controls, navigation availability)` as a semantic signature in volatile memory. Record neither full URLs nor full page text. For repeated headings, add the visible step number or a local ordinal. Track media time separately; including every timestamp in the page signature masks a navigation loop. Track the *action* alongside the signature: opening card two is a different attempt from opening card one.

Keep a pending postcondition for each action. A rerender that replaces a button node is not the same as progress. If a card expands then collapses between observations, inspect whether the player credited the visit. Do not toggle it again unless you know which state is missing.
