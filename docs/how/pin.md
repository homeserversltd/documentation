# Your PIN

Your box uses one personal **PIN** to protect the buttons that actually change how your box works. Reading your dashboard, browsing your media, or checking status stays wide open — and when you want to change a setting, your PIN confirms it is really you.

## PIN in once, then enjoy the ride

Nobody likes typing a passcode ten times in a row just to tweak a few settings. Your box follows a simple **PIN-in-once** rhythm:

1. Open any screen where you want to change a setting.
2. Type your PIN when the box asks.
3. **You're in!** Your screen remembers you for ordinary changes so you can get your work done smoothly.

Only a small handful of major changes will ask for your PIN a second time — and the screen will always tell you clearly when one comes up.

!!! info "Three different keys, three different jobs"
    It helps to picture your box having three separate keys so each one stays simple:

    - **Your PIN** — unlocks box settings and administrative changes.
    - **Your login password** — signs you into your user account.
    - **Your vault key** — unlocks encrypted storage drives and stored passwords.

## Browser and terminal

Your browser can remember **PIN-in-once**, but the terminal uses a **per-call PIN**. The `caduceus` command keeps no PIN session: for each protected call that needs a PIN, it prompts on `/dev/tty` or reads `flags.exousia.pin` from JSON on standard input, never from command-line arguments.

## Where to find your first PIN

Every Sovereign Three box (HomeServer, HomeSI, and HomeTV) ships with the same factory default Admin PIN: **`1`**.

That starter PIN is completely separate from the unique per-unit **Appliance Skeleton Key** printed on the physical sticker placed on your box:

- **Factory default Admin PIN (`1`):** opens **Admin Mode** on your box the very first time so you can get started right away.
- **Appliance Skeleton Key (on the unit sticker):** a unique password made just for your unit, used for your account login and encrypted storage.

Once you finish first-time setup, change the factory default Admin PIN to a personal PIN you like and remember easily. On HomeSI, enter **Admin Mode** and open **Admin → System → Secrets & Access → Change Admin PIN**.

!!! tip "Keep your real secrets private"
    - The factory default Admin PIN `1` is public across all new boxes, so change it on Day One.
    - Real secrets — your per-unit Appliance Skeleton Key, passwords, your own chosen PIN, API tokens, SSH keys, and vault keys — will never appear in this manual or in any printed setup booklet.
    - Never paste your chosen PIN, password, or key into a chat, a shared note, or a command line where someone else might read it.

!!! note "For the assistant"
    1. Check the selected door’s requirements before making a change. A PIN-protected call that requires a PIN is refused without a valid one.
    2. When refused, the response names the exact reason: `exousia-pin-required`, `exousia-pin-wrong`, or `exousia-pin-not-yet-provisioned`.
    3. Ask the owner to enter the PIN directly on the box; never ask the owner to send the PIN in chat.
    4. See [CLI and API](../cli-and-api.md) for terminal PIN handling.
