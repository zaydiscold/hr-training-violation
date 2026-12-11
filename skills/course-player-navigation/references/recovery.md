# Recovery recipes

### Next is visible, but the lesson stays put

First distinguish disabled from obstructed. In the current frame, inspect the control's role, accessible name, enabled state, bounding box and the foreground dialog. A duplicate may be present for a mobile layout. Zero area means it is not the pointer target; it does not tell you why the duplicate exists. Use the visible enabled instance or its keyboard equivalent. Check that focus and heading change after a single activation. If Next is truly disabled, read the page instruction before looking for another way forward.

### The modal never goes away

A page container can acquire a class meaning “a modal is open”. That does not make the container itself the dialog. Select the visible dialog with its own heading and content, then an action *inside it*. An informational reference may only offer Close; a guided sequence may offer Continue as well. Use the action the dialog describes. After dismissal, verify the dialog disappeared and focus returned to the lesson. Otherwise stop instead of clicking the page behind it.

### A flip card or numbered step never gets credited

List the visible required controls in reading order. Keep a per-page ledger: `unseen`, `opened`, `credited`. Mark `opened` only after its content is visible; mark `credited` only on a visited indicator, count change or downstream unlock. A heading such as “2. Check the sample” may be wrapped around the actual accordion button. Prefer the control whose expanded state changes. A newly collapsed accordion can still be credited. Do not reset the ledger each time another panel collapses.

### A story scene keeps replaying

Separate four states: intro playing, choice available, outcome playing, next scene enabled. “Make a choice” appearing above a video is not evidence that the options are ready. Wait for enabled options. After the learner selects one, verify the selection and press the branch’s Continue, not a disabled page-level Next. If an outcome clip starts, keep the branch selected and let it end. A replay button usually means the clip already ended; don't turn it back on just because the playhead reads zero.

### Optional links create a cycle

Treat a return from optional content as an edge back to a known parent page, not a new page to exhaust. If the parent explicitly says time complete and Next is enabled, use Next. If the parent lists **required** items, open the next outstanding one; check the child heading before marking it visited. Let required media finish. If an action returns to the same parent without opening the child, log a failed transition, not a completed item. Keep required visits separate from optional visits.

### A video looks paused but time is moving

Inspect the lesson video, not a narration toolbar or hidden alternate player. Check the visible time twice. If it advances, leave it alone. If it does not, distinguish a user pause, buffering, captions/transcript mode and an actual end. Choose an offered playback rate, then check the displayed selection. A selected speed is not proof that the time requirement shrank. When the player explicitly pauses for inactivity, notify the learner; don't generate activity to impersonate attendance.

### The browser has multiple tabs or frames

Hold separate references for the assigned enrollment and its launched player. Resolve the frame by accessible content and expected owner. Use the automation client's frame support rather than trying to read across origins from the parent. A content delivery network serves assets; it does not determine whether the LMS credited a lesson. Do not inspect session tokens or move them between hosts. After a reload, discard stale node handles. If the new page is a different task, stop without clicking.

### Efficient waits without spamming

Prefer a wait for the expected heading, a dialog to disappear, media to end, or a specific enabled control. For slow writes, retry **reads**, not Submit. A practical starting budget is two no-change actions; for a delayed record, three reads with widening intervals. These are operator budgets, not claims about how long a course takes. If progress is visible, say what changed. At the limit report the last observation and leave the existing attempt intact.
