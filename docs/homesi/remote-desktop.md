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
3. Select your HomeSI in Moonlight and leave the four-digit pairing PIN on screen.
4. Pair using whichever of these options is easiest where you're sitting:

    - **Grab a phone or laptop on the couch (recommended, no monitor needed).** Leave the four-digit PIN visible on your TV or Moonlight screen, then open [your HomeSI web settings](https://si.home.arpa) on your phone or laptop (if you don't have a HomeServer, open `http://<your-homesi-address>` instead). Enter Admin Mode, go to **Admin → System → Connections → Remote Desktop**, enter the four digits from Moonlight in **Moonlight PIN**, give the device a name such as `HomeTV`, and choose **Pair**. Look for **Device paired.** (If you previously changed your Appliance Password, the dialog prompts for **Appliance Password** and **Show Devices** first.)
    - **Ask your HomeSI assistant, Hermes.** While Moonlight still shows the four-digit PIN, ask Hermes on your HomeSI to help pair the device. Keep the PIN and passwords out of chat. If Hermes needs you to enter the code yourself, use **Remote Desktop** in your HomeSI web settings.
    - **Use a monitor and keyboard at your HomeSI.** Plug a monitor, keyboard, and mouse into your HomeSI. On that desktop, click the Sunshine icon in the bottom-right system tray and choose **Open Sunshine**, or open `https://localhost:47990` in a browser on the HomeSI itself. The browser may warn about Sunshine's self-signed certificate; continue only after checking you're on the HomeSI at that exact localhost address. Sign in as **`owner`** with your **Appliance Skeleton Key** (from the sticker on your HomeSI), or your current Appliance Password if you've changed it. Open Sunshine's **PIN** page and submit the PIN from Moonlight. Sunshine's [getting started guide](https://docs.lizardbyte.dev/projects/sunshine/latest/md_docs_2getting__started.html) explains the first-time setup.

5. Choose the desktop in Moonlight to see and control your HomeSI from the other device.

!!! tip "Same desk, different screen"
    Streaming shows the owner's desktop, not a second copy of your files. Keep your network and paired devices trusted, and close the stream when you are finished.

## Your assistant's own screen

Hermes has a separate screen of his own, without a physical monitor, that starts when he needs it. That private workspace is distinct from your Sway desktop, even though you can also ask him to help with your screen. For a closer look at windows, workspaces, and screenshots, see [Controlling your screens with Sway](../how/sway-control.md).

!!! note "For the assistant"
    Act on the owner's screen only when asked. The shipped face routes are `face/app`, `face/badge`, `face/bar`, `face/dictate`, `face/fetch`, `face/focus`, `face/launch`, `face/launcher-cache`, `face/meter`, `face/screenshot`, `face/volume`, and `face/workspace`. For screen-control guidance and the distinction between sessions, see [Controlling your screens with Sway](../how/sway-control.md) and [Ask Hermes for a hand](ask-hermes.md).

    When the owner asks for Moonlight pairing help, use `screen/sunshine-status` on HomeSI to check for pending requests and paired devices. Use `screen/sunshine-pair` for the request the owner wants to pair, or `screen/sunshine-unpair` for the paired device the owner asks to remove. Never ask for a pairing PIN or password in chat, and never print, log, or expose the PIN, Appliance Skeleton Key, or Sunshine password. If the owner needs to enter a PIN or password, direct them to the **Remote Desktop** dialog or the local Sunshine form.
