# Sign in to your Hermes Dashboard

When you open your **Hermes Dashboard** from a browser on your home network, you will see a sign-in screen asking for a username and password. That lock is there on purpose: your dashboard can view your assistant's tools, memory, and settings, so your HomeSI makes sure only you can walk in.

## Your first sign-in

Every HomeSI leaves the bench with one unique **skeleton key** generated just for that box. You will find it printed on the **sticker on your HomeSI**.

- **Username:** `owner`
- **Password:** your box's **skeleton key** (from the sticker on your HomeSI)

```text
  HomeSI web screen (settings) ──► Enter Admin ──► Your PIN
  Hermes Dashboard (assistant) ──► Sign In     ──► owner + Skeleton Key
```

!!! info "PIN vs. Skeleton Key: two different doors"
    It is easy to mix these up on day one, so think of them like two keys on your keychain:

    - **Your PIN** unlocks **Admin** controls on your HomeSI web screen (updates, portals, secrets, and system settings). See [Your PIN](../how/pin.md).
    - **Your Skeleton Key** (with username `owner`) signs you into the **Hermes Dashboard** and your box's `owner` account.

## Change your dashboard password

Once you have signed in, you can switch the Hermes Dashboard to any password you prefer without touching your box's skeleton key:

1. Open your HomeSI web screen and select **Enter Admin**.
2. Enter your PIN to unlock the **Admin** tab.
3. Open **Admin → System → Secrets** and find **Hermes dashboard login**.
4. Enter your new password (12 to 256 characters) and save.

Your username stays `owner`. Your HomeSI updates the dashboard configuration, rotates its session key so older browser sessions are signed out, and restarts the dashboard automatically.

!!! tip "What if your HomeSI is ever reinstalled?"
    A fresh reinstall resets the Hermes Dashboard password back to your box's skeleton key — the password on the sticker on your HomeSI. Keep your box and its sticker somewhere safe.

!!! info "What's happening under the hood"
    When your HomeSI is first set up, it creates one unique skeleton key for that machine and writes your dashboard login (`owner` plus that key) into Hermes's private configuration, along with a separate session-signing key derived for your box so you stay signed in across restarts. Nothing is shared with any cloud account — every check happens right on your HomeSI.

!!! note "For the assistant"
    1. Never ask the owner to paste their skeleton key, PIN, or dashboard password into chat.
    2. Updating the dashboard password is an administrative action requiring PIN attendance: `POST /api/v1/hermes/dashboard-login` with `{"password": "<new password>"}` (12–256 printable characters, no control characters).
    3. Saving rotates the dashboard session signing secret and restarts `hermes-dashboard.service`; the username remains `owner`.
