# Stream your HomeSI with Moonlight

Your HomeTV comes with **Moonlight** ready to go, so you can bring your **HomeSI** desktop right into the living room. Your HomeSI shares its desktop over your home network with **Sunshine**, and Moonlight on your HomeTV receives it — like carrying your desk straight to the couch.

```text
  HomeSI desktop ──► Sunshine ──► home network ──► Moonlight on your HomeTV
```

## Pair and connect

1. Make sure both your HomeTV and your HomeSI are on the same home network.
2. Open the launcher on the top bar and choose **Moonlight**.
3. Wait a moment for Moonlight to spot your HomeSI on the network. If it does not appear automatically, choose the add-host button and enter your HomeSI's network address.
4. Select your HomeSI in Moonlight — it will display a four-digit pairing PIN on screen.
5. Open Sunshine's web interface in a browser on your HomeTV (or another device on your home network) at `https://<your-homesi-address>:47990`, replacing `<your-homesi-address>` with your HomeSI's network address.

    On your first visit, the browser will warn you that Sunshine uses a self-signed certificate. That is normal on your own network. Confirm the address belongs to your HomeSI before continuing.

    When Sunshine asks you to sign in, enter **`owner`** as the username and your **Appliance Skeleton Key** (from the sticker on your HomeSI) as the password, then open Sunshine's **PIN** page.

6. Enter the pairing PIN from Moonlight into Sunshine's **PIN** page and submit it. Enter pairing codes and passwords directly on your devices, never in chat.
7. Choose the desktop in Moonlight to open your live HomeSI session on your television.

!!! tip "Same desk, living-room screen"
    Streaming shows your live HomeSI desktop rather than a second copy of your files — anything you start at your desk is waiting right where you left it. Close the stream when you are finished, and keep your home network and paired devices trusted.

!!! info "Need to pause a stream or switch apps?"
    Moonlight runs in its own window on your HomeTV desktop, so you can move it to a dedicated workspace or switch back to Chromium and Settings anytime. See [Your screen and top bar](screen-and-bar.md) and [Controlling your screens with Sway](../how/sway-control.md) for workspace tips.

!!! note "For the assistant"
    Moonlight is installed at `/usr/local/bin/moonlight` with its desktop entry at `/usr/share/applications/moonlight.desktop`. Launch or focus it only when the owner asks, using the shipped `face/launch`, `face/focus`, and `face/workspace` routes. Never request, read, or relay the owner's Skeleton Key, Sunshine password, or Moonlight pairing PIN; let the owner enter those directly.
