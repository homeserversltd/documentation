# Your screen and top bar

Your HomeTV brings a whole desktop to the big screen. Sway arranges its windows, while the Waybar at the top keeps useful controls within reach. Think of workspaces as separate little tables: you can leave an app on one and return to it later.

## Find your way around

1. Use the launcher on the bar to open an app, such as Chromium for browsing, Kitty for a terminal, or Settings for your box.
2. Use the workspace controls on the bar to move between workspaces. Switching workspaces does not require closing the windows you left behind.
3. Use the bar's volume control to make the room comfortable; see [Sound](sound.md) to choose where it plays.

!!! example "Try another workspace"
    Open a browser, switch to another workspace, and open Settings there. Switch back to find your browser again.

## Dictation and screenshots

Voice dictation lets you put spoken words into text when a microphone is available. Screenshots capture what is on screen; ask your assistant to help take one when you want to keep or check a picture. A screenshot can include private information, so check it before sharing.

!!! info "Under the hood"
    Sway manages the windows; Waybar shows the bar, and notifications appear through Dunst. You can learn more in [Controlling your screens with Sway](../how/sway-control.md).

!!! note "For the assistant"
    Inspect or operate the owner's session using the shipped `face/app`, `face/badge`, `face/bar`, `face/dictate`, `face/focus`, `face/launch`, `face/meter`, `face/screenshot`, `face/volume`, and `face/workspace` routes. Ask before recording speech, capturing a screen, or changing the owner's session; do not share a capture without permission.
