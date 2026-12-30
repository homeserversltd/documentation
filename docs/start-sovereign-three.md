# Set up your Sovereign Three

Welcome to your Sovereign Three! Whether you are unboxing all three appliances on the same afternoon or starting with one and adding the others later, this guide puts the whole household setup in one calm, friendly order.

```text
  1. HomeServer & Wi-Fi ──► 2. Unlock Vault & House Certificate
                                        │
                                        ▼
  5. Hermes in Agora ◄── 4. HomeTV & Moonlight ◄── 3. HomeSI, Link-Up, PIN & Offline Chat
         │
         ▼
  6. Build something with Hermes (optional)
```

Every Sovereign Three box shares one simple ground rule for its two starting keys:

- **Factory default Admin PIN:** **`1`** — the same starter PIN on every new HomeServer, HomeSI, and HomeTV. You use it to unlock **Admin Mode** for the first time, then change it to your own PIN right away.
- **Appliance Skeleton Key:** a **unique** password printed on the physical sticker placed on each box. It is separate from the Admin PIN and is never the same across two units.

For the full picture of how the PIN, login password, and vault key stay separate, see [Your PIN](how/pin.md).

## Setup order at a glance

### 1. Plug in your HomeServer and wire your Wi-Fi

Your HomeServer sits between your internet modem and the rest of your home network so it can run your local `home.arpa` addresses and protect your household traffic.

- **Connect WAN:** run an Ethernet cable from your modem to the **WAN** port on your HomeServer.
- **Connect LAN:** run a second Ethernet cable from the **LAN** port on your HomeServer to your home Wi-Fi gear — a mesh system in **Access Point** mode, a Wi-Fi router in **Access Point** mode, or a network switch feeding a dedicated **Access Point**.
- **Plug in storage and power:** connect your storage drive, plug in the HomeServer power adapter, turn it on, and briefly power-cycle your modem so it introduces itself cleanly.

See **Plug it in** under **Start here** on your HomeServer manual for diagrams of all three household Wi-Fi layouts and tips for placing your HomeTV when there is no wall Ethernet jack nearby.

### 2. Unlock your Vault and trust the House Certificate on one device

Grab a phone, tablet, or laptop on your home Wi-Fi and open `https://home.arpa` in a browser.

1. When prompted to **Unlock encrypted storage**, enter the unique **Appliance Skeleton Key** from the sticker on your HomeServer and choose **Unlock Vault**.
2. Enter **Admin Mode** with the factory default Admin PIN **`1`**, then change it right away to a personal PIN you will remember.
3. Open **Admin → Install Certificate** and install and trust the **House Certificate** on that device so your browser recognizes your household sites: `https://home.arpa`, `https://si.home.arpa`, `https://agora.home.arpa`, `https://git.home.arpa`, and `https://ci.home.arpa`.
4. If you are using a new, uninitialized USB drive, open storage controls in **Admin Mode**. *NOTICE:* **Make this my NAS** erases the selected drive and encrypts it with LUKS2; confirm it is the right drive and keep a separate copy of anything important first, then select **Make this my NAS**.
5. Open **Admin → Updates** and turn on **Automatic updates** so your HomeServer stays current. See [Updates](how/updates.md) for how updates work safely.

!!! tip "One certificate, every room"
    One House Certificate covers your HomeServer (`https://home.arpa`), HomeSI (`https://si.home.arpa`), Agora chat (`https://agora.home.arpa`), Forgejo (`https://git.home.arpa`), and Woodpecker (`https://ci.home.arpa`).

### 3. Plug in your HomeSI, accept House Link-Up, change your PIN, and say hello to Hermes

Now give your HomeSI power and an Ethernet cable to your home network (or connect through your **Access Point** / switch).

If your HomeServer runs your home network, HomeSI automatically trusts your HomeServer's **House Certificate** the first time it starts on that network. If you started HomeSI on its own first, just connect it to your HomeServer's network and restart HomeSI.

1. **Accept House Link-Up:** open `https://home.arpa` on your device and accept the link-up request so your HomeServer connects to your HomeSI as `https://si.home.arpa`.
    - *No HomeServer yet?* Skip House Link-Up and open `http://<your-homesi-address>` in your browser using the address shown in your router's device list.
2. **Unlock Admin Mode:** open `https://si.home.arpa` (or `http://<your-homesi-address>`), choose **Enter Admin Mode**, and type the factory default Admin PIN **`1`**.
3. **Change your Admin PIN right away:** open **Admin → System → Secrets & Access → Change Admin PIN**. Enter **`1`** in **Current PIN**, choose your new PIN in **New PIN** and **Confirm New PIN**, and select **Change PIN**.
4. **Say hello offline:** your HomeSI comes with a starter chat model already on the box and ready for Hermes to use. Open the **Hermes Dashboard** and say hello. You don't need to download a model or have an internet connection.
    - *Want to use another local model, or is the slot empty?* Under **SI → Model shelf**, choose a **Text-to-Text** model already on your HomeSI. Select **Load** if the slot is empty or **Swap in** if a model is already loaded.
    - *Switching models or going back to local chat?* Open **Hermes Assistant → Settings…** and make sure **Think with the model on this HomeSI** is on. If you switch it on, leave **Restart the assistant after switching** checked.

5. **Turn on updates:** open **Admin → Updates** and turn on **Automatic updates** so your box stays current. See [Updates](how/updates.md) for how updates work safely.

If you later replace your HomeServer's household **root** certificate, choose **Enter Admin Mode** on HomeSI and go to **Admin → Updates → Renew household trust**. Approve only if you expected the root certificate to change.

### 4. Plug in your HomeTV and pair Moonlight from your phone or laptop

Connect your HomeTV to your television with HDMI, connect power, and join your home network (via Ethernet, a nearby mesh node port, or Wi-Fi).

1. Select the matching HDMI input on your TV and wait for the HomeTV desktop and bottom bar to appear.
2. In **Settings**, unlock Admin Mode with the factory default Admin PIN **`1`**, change it to your own PIN, and turn on **Automatic updates** under **Updates**.
3. Open **Moonlight** from the bottom bar launcher and select your HomeSI. **Leave the 4-digit Moonlight PIN visible on the TV screen.**
4. While sitting comfortably on the couch, grab your phone or laptop and open `https://si.home.arpa` (or `http://<your-homesi-address>` if you do not have a HomeServer).
5. Enter **Admin Mode**, open **Admin → System → Connections → Remote Desktop**, enter the 4-digit **Moonlight PIN**, keep or edit **Device Name** (such as `HomeTV`), and select **Pair**.

Once you see **Device paired.**, choose your desktop in Moonlight on the TV and your HomeSI appears right in the living room.

### 5. Connect Hermes to Agora

Give your assistant its own chat account so your household can message Hermes from desktop browsers and phones.

1. Open `https://agora.home.arpa` on your HomeServer and choose **Create Account** to make a dedicated account just for Hermes (separate from your personal account).
2. On your HomeSI web screen (`https://si.home.arpa`, or `http://<your-homesi-address>` without a HomeServer), enter **Admin Mode** and open **Admin → System → Connections → Matrix** to open **Chat with your assistant**.
3. Keep **Matrix server address** at `https://matrix.home.arpa`, enter the bot's **Bot username** and **Bot password**, fill in **Who can message your assistant** (or check **Let everyone with an account on your Matrix server message the assistant**), and select **Connect**.

HomeSI signs in once as its own device and stores the session in your vault — so signing out of Agora in a browser never disconnects Hermes. Leave **Access token (advanced / optional)** blank unless you specifically prefer managing a raw token.

!!! example "You're all set!"
    Open Agora from your own personal account and send Hermes a quick hello in a direct message. If you've changed your model settings and want to use local chat, check that a **Text-to-Text** model is loaded under **SI** and that **Think with the model on this HomeSI** is on under **Hermes Assistant → Settings…**. See [How your backups work](how/backups.md) whenever you are ready to plan routine backups.

### 6. Build something with Hermes (optional)

Want a family chore board that works the way your household does? Ask Hermes to make it a tab on your HomeServer. You can start with one job for the tab to do and add more later.

If Hermes runs on your HomeSI, connect it to your HomeServer's Forgejo once. Open [git.home.arpa](https://git.home.arpa) and sign in as `owner` with **your HomeServer's Appliance Skeleton Key** from the HomeServer sticker, not your HomeSI's. If you changed the Forgejo password, use the one you chose instead.

In Forgejo, open **Settings → Applications**, expand **Select permissions**, and create an access token with **`repository`: Read and Write** and **`user`: Read and Write**. Copy it when Forgejo shows it. On HomeSI, enter **Admin Mode** and save it under **Admin → System → Secrets & Access → Your Keys → Your HomeServer's Forgejo token**, not in chat.

Send Hermes a message in Agora, such as: “Build us a family chore board where the kids check off jobs and we approve them.” At the first pull request, choose to review each change yourself or give Hermes standing authority to propose and merge tab changes. Your HomeServer handles builds without pairing HomeSI as a build helper.

After the merge, wait for the matching Release build to succeed in [Woodpecker](https://ci.home.arpa), or ask Hermes to check. Once the Release is ready, open [home.arpa](https://home.arpa) and choose **Admin Mode → `+` → Add a tab → Install a custom tab**. You install the tab once yourself, even if Hermes has standing permission to merge changes.

See [Make your own tab with Hermes](https://docs.home.arpa/services/your-own-tab/) and [Save and review changes (Thyrsus)](https://docs.home.arpa/services/thyrsus/). In the HomeSI sidebar, both are under **Use your box**. In the HomeServer sidebar, look under **Use your box → Your screen** for **Your own tab** and **Thyrsus: commit with your assistant**.

!!! note "For the assistant"
    1. Walk the owner through setup in order: HomeServer and Wi-Fi, vault and House Certificate, HomeSI and first offline chat, HomeTV and Moonlight, then Hermes in Agora. Offer Step 6 only if the owner wants to build a tab.
    2. Never ask the owner to paste a user-chosen PIN, Appliance Skeleton Key, Matrix password, or access token into chat. Direct them to enter values directly in the appliance web form.
    3. Use `http://<your-homesi-address>` only as the fallback when the household does not have a HomeServer providing `https://si.home.arpa`.
    4. For a first tab, check the Forgejo connection and direct the owner to **Your Keys** on HomeSI if the token is missing. Follow the custom-tab and Thyrsus guides; ask for the owner's review preference when you share the first proposal.
