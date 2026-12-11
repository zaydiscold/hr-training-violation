/* Read-only page expression. Evaluate in the selected lesson frame, not the dashboard.
   Returns counts and states, never labels, field values, page text or addresses. */
(() => {
  const visible = el => {
    const box = el.getBoundingClientRect(), style = getComputedStyle(el);
    return box.width > 0 && box.height > 0 && style.display !== 'none' &&
      style.visibility !== 'hidden' && !el.closest('[hidden],[inert],[aria-hidden="true"]');
  };
  const enabled = el => !el.matches(':disabled') && !el.closest('[aria-disabled="true"]');
  const dialogs = [...document.querySelectorAll('dialog[open],[role="dialog"],[role="alertdialog"]')].filter(visible);
  const scope = dialogs.at(-1) || document;
  const controls = [...scope.querySelectorAll('button,[role="button"],input[type="submit"]')];
  const media = [...scope.querySelectorAll('video,audio')].filter(visible);
  return {
    dialogCount: dialogs.length,
    visibleControls: controls.filter(visible).length,
    enabledVisibleControls: controls.filter(el => visible(el) && enabled(el)).length,
    hiddenControls: controls.filter(el => !visible(el)).length,
    expandedControls: [...scope.querySelectorAll('[aria-expanded="true"]')].filter(visible).length,
    mediaStates: media.map(el => el.ended ? 'ended' : el.paused ? 'paused' : 'playing')
  };
})()
