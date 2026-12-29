# Set up your HomeSI

Welcome home! Let's connect your HomeSI, open its screen, and introduce you to the two separate locks that help keep your settings and assistant yours.

```text
  Power + Ethernet ──► HomeSI ──► home network ──► your browser
                           └────► a connected display, if you prefer
```

## Connect and wake your box

1. Connect an Ethernet cable from your HomeSI to your home network.
2. Connect the power supply, then press the power button and give the box time to start.
3. **If you have a HomeServer (recommended):** open `https://home.arpa` on a phone or laptop that trusts your House Certificate and accept the **House Link-Up** invitation for your HomeSI. Once linked, open your HomeSI web screen at `https://si.home.arpa`.
4. **If you do not have a HomeServer:** open `http://<your-homesi-address>` in a browser on the same network (check your router's device list for your HomeSI's address), or use a monitor connected directly to the HomeSI.

!!! tip "Your guide is close by"
    On the HomeSI web screen, open the Manual portal to return to these pages whenever you need them.

## Unlock settings, change your PIN, and sign in

1. Know your two starting keys — they have separate jobs:
   - **Factory default Admin PIN:** **`1`** (the same starter PIN on every new HomeSI).
   - **Appliance Skeleton Key:** a unique password printed on the physical sticker placed on your HomeSI. Keep the unit and sticker somewhere trusted.
2. On the HomeSI screen, choose **Enter Admin Mode** and enter the factory default Admin PIN **`1`** when asked.
3. **Change your Admin PIN right away:** open **Admin → System → Secrets & Access → Change Admin PIN**. Type **`1`** in **Current PIN**, enter your personal PIN in **New PIN** and **Confirm New PIN**, and select **Change PIN**. This changes your household Admin PIN while leaving your Admin Password, vault passphrase, and unit sticker separate.
4. Open the **Hermes Dashboard** portal and sign in using the unique **Appliance Skeleton Key** from the sticker on your HomeSI. See [Sign in to your Hermes Dashboard](sign-in.md) for the username and the separate dashboard password.

!!! info "Two locks, two jobs"
    Your Admin PIN opens administrative controls on the HomeSI screen (and starts as **`1`** until you change it). Your Appliance Skeleton Key is the unique initial account password from the sticker on your box. Enter either only in the appropriate prompt, never in a message or shared note. Learn more in [Your PIN](../how/pin.md).

## Say hello offline

Your HomeSI comes with a starter chat model already on the box and ready for Hermes to use offline. Open the **Hermes Dashboard** and say hello. You don't need to fetch a model or connect to the internet.

- **Want to use another local model, or is the slot empty?** With **Admin Mode** open, select the **SI** tab and open **Model shelf**. Choose a **Text-to-Text** model already on your HomeSI. Select **Load** if the slot is empty or **Swap in** if a model is already loaded.
- **Switching models or going back to local chat?** In the **SI** tab, open **Hermes Assistant → Settings…** and make sure **Think with the model on this box** is on. If you switch it on, leave **Restart the assistant after switching** checked.

See [Local AI models](local-models.md) for more about model roles.

## Turn on updates

With Admin Mode open, go to **Admin → Updates** and turn on **Automatic updates**. Check the displayed status after changing it. You remain in charge of your box; [Updates](../how/updates.md) explains what happens when an update runs.

!!! note "For the assistant"
    Never collect a user-chosen PIN, Appliance Skeleton Key, or password in chat. Direct the owner to **Admin → System → Secrets & Access → Change Admin PIN** on `https://si.home.arpa` (or `http://<your-homesi-address>` without a HomeServer) to change the Admin PIN from factory default `1`. PIN change uses `appliance/exousia-attendance/change-the-household-pin-under-the-current-exousia-attendance` with current document-bound attendance and both PINs entered privately by the owner. Update scheduling and model switching use the owner's attended screen.
