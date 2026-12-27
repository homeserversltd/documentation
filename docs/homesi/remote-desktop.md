# Your desktop, nearby or across the room

Your HomeSI has its own Sway desktop. You can sit at a monitor connected to the unit, or enjoy that desktop from another device on your home network. Sunshine streams the owner's desktop, and a Moonlight client receives it — rather like bringing your desk along to another room.

```text
  Monitor ──► HomeSI desktop ◄── Sunshine ── home network ── Moonlight on your device
```

## Use a monitor

Connect a monitor and your input devices to your HomeSI, then use the desktop on the connected display. You can open windows and move between workspaces just as you would at your desk.

## Stream to another device

1. Connect your HomeSI and the device you want to use to your home network.
2. Open a Moonlight client on that device and find your HomeSI. If it isn't discovered, add the HomeSI by its network address.
3. Open Sunshine's web interface:

    - **On your HomeSI:** Go to `https://localhost:47990` in a browser, or click the Sunshine icon in the bottom-right system tray and choose **Open Sunshine**.
    - **From another device on your home network:** Go to `https://<your-homesi-address>:47990`, replacing `<your-homesi-address>` with the same network address you use in Moonlight.

    On your first visit, your browser will warn you that Sunshine uses a self-signed certificate. That's normal. If you're on your home network and you've checked that the address is your own HomeSI's, you can continue past the warning. If you're not sure, stop and check the address before signing in.

    When Sunshine asks you to sign in, enter **`owner`** as the username and your **Appliance Skeleton Key** (from the sticker on your HomeSI) as the password. Then open Sunshine's **PIN** page. Sunshine's [getting started guide](https://docs.lizardbyte.dev/projects/sunshine/latest/md_docs_2getting__started.html) explains the first-time setup.

4. When Moonlight shows a pairing PIN, enter it in Sunshine's **PIN** page and submit it. Enter pairing information directly on your devices, never in chat.
5. Choose the desktop in Moonlight to see and control your HomeSI from the other device.

!!! tip "Same desk, different screen"
    Streaming shows the owner's desktop, not a second copy of your files. Keep your network and paired devices trusted, and close the stream when you are finished.

## Your assistant's own screen

Hermes has a separate screen of his own, without a physical monitor, that starts when he needs it. That private workspace is distinct from your Sway desktop, even though you can also ask him to help with your screen. For a closer look at windows, workspaces, and screenshots, see [Controlling your screens with Sway](../how/sway-control.md).

!!! note "For the assistant"
    Act on the owner's screen only when asked. The shipped face routes are `face/app`, `face/badge`, `face/bar`, `face/dictate`, `face/fetch`, `face/focus`, `face/launch`, `face/launcher-cache`, `face/meter`, `face/screenshot`, `face/volume`, and `face/workspace`. For screen-control guidance and the distinction between sessions, see [Controlling your screens with Sway](../how/sway-control.md) and [Ask Hermes for a hand](ask-hermes.md).
