# Activity and recording detail

**Activity** is your box’s diary. It can help you see when a setting changed,
when an update ran, or when something needed attention. You don’t need to check
it every day. **Basic** is the quiet default: it keeps the essentials and writes
less to the drive than the higher levels.

## Where to find it

| Your box | Where to look |
| --- | --- |
| HomeServer | Open your dashboard, enter Admin Mode, then choose **Admin → Activity**. |
| HomeSI | Enter Admin Mode and open **Admin**. **Activity** is the fourth tab, after **System**, **Drives**, and **Updates**. |
| HomeTV | Open **Settings → Activity**, just below **Updates**. If you normally use Settings without a PIN and Activity is locked, choose **Unlock with PIN** on that page. |

## The short version

```text
Basic -> turn detail up -> repeat the problem -> Copy for support -> back to Basic
```

## Recording detail

The higher levels keep what the lower levels record and add more. Changing the
level affects new activity only; it won’t fill in details from earlier events.

| Level | Name | What it records |
| --- | --- | --- |
| 1 | Basic | Important changes, sign-in attempts, and problems, with the fewest writes. |
| 2 | Standard | Adds things like sign-outs and scheduled jobs starting. |
| 3 | Detailed | Adds routine jobs that finish normally and ordinary status changes. |
| 4 | Verbose | Adds individual steps that make changes and more administrative activity. |
| 5 | Everything | Adds routine steps and diagnostic reads. This writes the most to the drive. |

On **HomeServer**, expand **Recording detail**. Levels 1–3 save when you choose
them; levels 4–5 ask you to confirm. On **HomeSI**, choose **Change…** next to
**Recording detail**, select a level, and choose **Save**. On **HomeTV**, expand
**Recording detail** and select a level.

!!! tip "Come back to Basic"
    Levels 4 and 5 write more to the drive and can make important events harder
    to spot. Use them briefly when you need them, then return to **1 — Basic**.

## When something is not working

1. Open **Activity** and look around the time the problem happened. If you can
   already see what went wrong, leave the recording level where it is.
2. If the diary doesn’t show enough, turn **Recording detail** up a level. Repeat
   the action that caused the problem, if it’s safe to do so.
3. Find the new entries and choose **Copy for support** (or **Copy** on HomeTV).
   Note the time and what you were trying to do.
4. Return **Recording detail** to **1 — Basic** so your box goes back to its
   quiet everyday setting.
5. If you’re still stuck, email [support@arpaservers.com](mailto:support@arpaservers.com).
   Tell us which box you have, what you expected, and what happened instead.
   Include any copied details that help explain it.

## Finding what you need

- **HomeServer and HomeSI:** Start with **All**, or narrow the view to problems,
  changes, access, updates and tasks, or status. On HomeServer, turn on **Show
  individual steps** if you need to see routine steps that were recorded.
- **HomeTV:** Turn on **Show only problems** for a shorter list. Turn it off to
  go back to the broader view, and choose **Show 10 more** to see older entries
  when available.

Filters change what you see, not what your box records or keeps.

## Copy for support

On HomeServer and HomeSI, use **Copy for support**. On HomeTV, open the event
that matters and choose **Copy**. Copying doesn’t send anything by itself. Paste
into a draft and look it over first. Leave out anything private that isn’t needed
to explain the problem, and never include your PIN or passwords.

## Clearing activity

Clearing requires your [Admin PIN](pin.md), either through the session you
already unlocked or when your box asks. It cannot be undone. Copy anything you
want to keep before choosing **Clear activity…** on HomeServer or **Clear log…**
on HomeSI and HomeTV. Your box asks you to confirm before removing entries.

When entries are removed, one entry that says the log was cleared is left on
purpose. Seeing it afterwards does not mean the clear failed.

## How long activity stays

Your box automatically tidies entries older than 90 days. It can keep an older
entry if it still points to an unresolved problem. Simply viewing Activity
writes nothing to the drive; you’re reading what’s already there.

!!! note "For the assistant"
    Use the appliance’s authorized local connection. Have the owner unlock it directly on the box when needed; never ask for the PIN in chat.

    **Read only:**

    - Page through entries with `caduceus logs read` or `POST /api/v1/appliance/hyalos-appliance-log/list-one-page-of-the-appliance-log-by-its-offset-and-limit` using `offset` and `limit`.
    - Read recent entries with `caduceus hyalos tail` or `POST /api/v1/appliance/hyalos-appliance-log/read-the-newest-appliance-log-lines-filtered-by-kind-organ-world-level-and-ok`.
    - Read the current level with `caduceus hyalos level` or `POST /api/v1/appliance/hyalos-appliance-log/read-the-appliance-log-level`.

    **Changes:**

    - Set the level (1–5) with `caduceus hyalos level <level>` or `POST /api/v1/appliance/hyalos-appliance-log/set-the-appliance-log-level` using `level`. Ask before raising it to 4 or 5 and offer to return it to 1 when finished.
    - Clear entries with `caduceus hyalos clear` or `POST /api/v1/appliance/hyalos-appliance-log/clear-the-appliance-log-all-or-by-kind-and-verb` only with explicit owner consent for the entries to be cleared. Without filters, clearing removes all entries. An unlocked session is not consent.
