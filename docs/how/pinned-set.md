# Three parts update together

Three parts of your box must always agree with each other:

1. Caduceus, the control program.
2. The staff, the set of small programs that Caduceus calls to do the work.
3. Your screen: the website on a HomeServer, the portal on a HomeSI, the desktop on a HomeTV.

These three are a pinned set.

## The rule

- If one of the three gets an update, all three get the update.
- All three must pass their checks before the new set is used.
- If one fails, all three go back to the set that worked before.
- Your box never runs a mix of old and new.

## Why

A button on the screen sends a request to Caduceus. Caduceus calls a staff program. If the screen is new and the staff is old, the button can ask for something the staff does not know. The pinned set stops that.

## What you see

If an update is red, your box still runs the last set that worked. You do not need to repair anything. Run the update again later.
