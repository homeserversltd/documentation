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
5. Leave the PIN on screen and pick the pairing option that suits you:

    - **Grab a phone or laptop on the couch (recommended, no monitor needed).** Leave the four-digit Moonlight PIN visible right on your TV, then open [your HomeSI web settings](https://si.home.arpa) on your phone or laptop (if you don't have a HomeServer, open `http://<your-homesi-address>` instead). Enter Admin Mode, go to **Admin → System → Connections → Remote Desktop**, enter the four digits from Moonlight in **Moonlight PIN**, give the device a name such as `HomeTV`, and choose **Pair**. Look for **Device paired.** (If you previously changed your Appliance Password, the dialog prompts for **Appliance Password** and **Show Devices** first.)
    - **Ask your HomeSI assistant, Hermes.** While Moonlight still shows the four-digit PIN, ask Hermes on your HomeSI to help pair your HomeTV. Keep the PIN and passwords out of chat. If Hermes needs you to enter the code yourself, use **Remote Desktop** in your HomeSI web settings.
    - **Use a monitor and keyboard at your HomeSI.** Plug a monitor, keyboard, and mouse into your HomeSI. On that desktop, click the Sunshine icon in the bottom-right system tray and choose **Open Sunshine**, or open `https://localhost:47990` in a browser on the HomeSI itself. The browser may warn about Sunshine's self-signed certificate; continue only after checking you're on the HomeSI at that exact localhost address. Sign in as **`owner`** with your **Appliance Skeleton Key** (from the sticker on your HomeSI), or your current Appliance Password if you've changed it. Open Sunshine's **PIN** page and submit the PIN from Moonlight.

6. Choose the desktop in Moonlight to open your live HomeSI session on your television.

!!! tip "Same desk, living-room screen"
    Streaming shows your live HomeSI desktop rather than a second copy of your files — anything you start at your desk is waiting right where you left it. Close the stream when you are finished, and keep your home network and paired devices trusted.

!!! info "Need to pause a stream or switch apps?"
    Moonlight runs in its own window on your HomeTV desktop, so you can move it to a dedicated workspace or switch back to Chromium and Settings anytime. See [Your screen and top bar](screen-and-bar.md) and [Controlling your screens with Sway](../how/sway-control.md) for workspace tips.

!!! note "For the assistant"
    Moonlight is installed at `/usr/local/bin/moonlight` with its desktop entry at `/usr/share/applications/moonlight.desktop`. Launch or focus it only when the owner asks, using the shipped `face/launch`, `face/focus`, and `face/workspace` routes.

    When the owner asks for Moonlight pairing help, use `screen/sunshine-status` on HomeSI, not on HomeTV, to check for pending requests and paired devices. Use `screen/sunshine-pair` for the request the owner wants to pair, or `screen/sunshine-unpair` for the paired device the owner asks to remove. Never ask for a pairing PIN or password in chat, and never print, log, or expose the PIN, Appliance Skeleton Key, or Sunshine password. If the owner needs to enter a PIN or password, direct them to the **Remote Desktop** dialog or the local Sunshine form.
