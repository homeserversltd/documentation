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

## Connect Nous Portal or another AI provider

Your Dashboard login opens Hermes on your HomeSI. Signing in to a cloud provider is a separate step, and you only need it if you want to use that provider's models.

1. Open **Hermes Dashboard** and sign in as `owner` with the **Appliance Skeleton Key** from your unit sticker, or your current **Owner Password** if you've changed it.
2. Open **Keys** in the sidebar. Under **OAuth**, sign in to **Nous Portal** or another listed provider. If your provider uses an API key instead, enter it in that provider's field under **Providers**. Put the key in that field, not in a chat message.
3. Open **Models** in the sidebar and choose the provider and model you want Hermes to use.

Switching between local and cloud models is manual. On your HomeSI web screen, enter **Admin Mode** and open **SI → Hermes Assistant → Settings…**. Turn **Think with the model on this HomeSI** off to use the cloud provider and model you picked in the Dashboard. Turn it back on to return to your loaded local **Text-to-Text** model.

## Change your Owner Password

1. On your HomeSI web screen, select **Enter Admin Mode** and enter your Admin PIN.
2. Open **Admin → System → Secrets & Access → Admin Password**.
3. Enter your current password and your new password, confirm the new password, and choose **Update Password**.

This updates your `owner` login (on the device and over SSH), the Keyman admin key store, Sunshine remote desktop, and the Hermes Dashboard together. Sunshine and the dashboard may briefly disconnect when you save. Reconnect using `owner` and your new password if prompted.

Changing your Owner Password also sets or updates your personal vault unlock password (slot 2). Your physical **Appliance Skeleton Key** sticker still unlocks the vault for recovery (slot 0) unless you've flipped the breaker. Your **Admin PIN** and browser keyring stay separate. See [Secrets and your vault](secrets-and-vault.md).

**Admin → System → Device Ownership → Flip the Breaker** is a separate, permanent step that removes sticker recovery. You don't need it to change your password. If you're considering it, read [Flip the Breaker](../how/keys.md#flip-the-breaker-remove-factory-sticker) first.

!!! info "What's happening under the hood"
    Your HomeSI checks the dashboard login locally. It isn't a cloud account.

!!! note "For the assistant"
    The canonical administrative action is `POST /api/v1/storage/keyman-vault/set-the-keyman-admin-password-from-an-old-password-to-a-new-password`. It requires the owner's explicit request and Admin PIN attendance. Direct the owner to enter credentials in the HomeSI form. Never ask for or paste the Appliance Skeleton Key, a password, a vault unlock passphrase, or a PIN in chat.
