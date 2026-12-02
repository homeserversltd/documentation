# One door for every button

Your box has one control program. Its name is Caduceus.

Every screen sends its requests to Caduceus: the website, the settings window on a TV, the command line and your assistant. No screen changes the box by itself.

## What this means for you

- A button does the same thing on every screen. The same program does the work.
- Caduceus gives one answer for each request. The answer says if the work was done. If the work was not done, the answer names the first thing that is missing.
- A box can only do what it was built to do. Each kind of box is built with its own list of features. A feature that is not on the list is not on the box.

## For the assistant

1. Send each request to `/api/v1/<request path>` on this box's Caduceus.
2. Read the answer. The field `ok` says if the work was done. The field `firstMissingSignal` names what is missing.
3. Read `/api/v1/carapace` to learn which features this box has.
4. Do not look for a second way in. There is none.
