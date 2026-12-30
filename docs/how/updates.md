# Updates

Your box stays fresh through one calm, predictable update keeper named **Harmonia**. No surprise reboots in the middle of a movie, and no mysterious changes behind your back.

## You are in the driver's seat

Out of the box, automatic updates start **off** until you choose to turn them on. You can flip automatic updates on in your box's settings, or run a one-time update whenever the mood strikes.

Curious about the pace and safety net for updates? Learn about [Safe mode and Developer mode](update-modes.md).

## What happens when an update runs

```text
  1. Inspect each part ──► 2. Compare with latest release ──► 3. Update only what changed ──► 4. Green or Red report
```

1. **Check the shelf.** Harmonia looks over each piece installed on your box.
2. **Compare notes.** It checks each piece against the newest released version.
3. **Swap only what changed.** If something is newer, Harmonia updates it cleanly. If everything is already current, it leaves your box completely untouched.
4. **Clear report.** At the end, Harmonia gives you a simple result — **green** if everything succeeded, or **red** if something needed to wait.

## What an update promises *never* to do

- **No surprise apps.** An update never installs brand-new programs that were not part of your box when it was built.
- **Your edits stay yours.** If you customized a settings file and a newer template arrives, Harmonia shows you the difference and lets you say yes or no.
- **Your files are off-limits.** Your movies, music, photos, documents, and backups are never touched or deleted by an update.

!!! info "What's happening under the hood"
    In Safe mode, protected parts have an automatic rollback if an update hits a snag. Developer mode follows the newest releases without that automatic rollback.

!!! note "For the assistant"
    1. Read the current state with `caduceus update status` or `POST /api/v1/appliance/harmonia-update-engine/read-the-harmonia-update-profile-state-and-route-presence`.
    2. Check for available updates and record the check with `POST /api/v1/appliance/harmonia-update-engine/verify-whether-a-harmonia-update-is-available-and-record-the-check`.
    3. Run an update only with the owner's explicit consent and PIN attendance: `POST /api/v1/appliance/harmonia-update-engine/converge-this-appliance-to-the-latest-harmonia-sources-now`. Have the owner enter the PIN on the box, never in chat.
    4. Read past runs with `POST /api/v1/appliance/harmonia-update-engine/list-every-harmonia-update-history-entry`.
