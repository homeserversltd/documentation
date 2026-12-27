# Sign in to your Hermes Dashboard

When you open your **Hermes Dashboard** from a browser on your home network, you will see a sign-in screen asking for a username and password. That lock is there on purpose: your dashboard can view your assistant's tools, memory, and settings, so your HomeSI makes sure only you can walk in.

## Your first sign-in

Your HomeSI's **Appliance Skeleton Key** is printed on the sticker on your box. It's your initial Owner Password.

- **Username:** `owner`
- **Password:** your **Appliance Skeleton Key** the first time, or your current Owner Password if you've changed it

```text
  HomeSI web screen (settings) ──► Enter Admin Mode ──► Admin PIN
  Hermes Dashboard (assistant) ──► Sign In          ──► owner + Owner Password
```

!!! info "Admin PIN and Owner Password: two different doors"
    The **Admin PIN** unlocks **Admin** controls on your HomeSI web screen. See [Your PIN](../how/pin.md). The **Owner Password** signs you into the `owner` account, including the Hermes Dashboard.

## Change your Owner Password

1. On your HomeSI web screen, select **Enter Admin Mode** and enter your Admin PIN.
2. Open **Admin → System → Secrets & Access → Admin Password**.
3. Enter your current password and your new password, confirm the new password, and choose **Update Password**.

This updates your `owner` login (on the device and over SSH), the Keyman admin key store, Sunshine remote desktop, and the Hermes Dashboard together. Sunshine and the dashboard may briefly disconnect when you save. Reconnect using `owner` and your new password if prompted.

Your **Admin PIN** and **encrypted vault unlock passphrase** are separate. Changing the Owner Password doesn't change either one. See [Secrets and your vault](secrets-and-vault.md).

!!! tip "What if your HomeSI is ever reinstalled?"
    A fresh reinstall resets the Hermes Dashboard to the initial password: the **Appliance Skeleton Key** on your HomeSI sticker. Keep your box and sticker somewhere safe.

!!! info "What's happening under the hood"
    Your HomeSI checks the dashboard login locally. It isn't a cloud account.

!!! note "For the assistant"
    The canonical administrative action is `POST /api/v1/storage/keyman-vault/set-the-keyman-admin-password-from-an-old-password-to-a-new-password`. It requires the owner's explicit request and Admin PIN attendance. Direct the owner to enter credentials in the HomeSI form. Never ask for or paste the Appliance Skeleton Key, a password, a vault unlock passphrase, or a PIN in chat.
