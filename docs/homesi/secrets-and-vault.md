# Secrets and your vault

Passwords and API keys are easier to care for when they have a safe home. Your HomeSI keeps saved secrets in an encrypted vault: like a locked drawer, it holds the value while the label helps you remember what it is for.

```text
  Your Keys ──► name and optional note ──► encrypted vault
```

## Add, replace, or remove a secret

1. On your HomeSI screen, choose **Enter Admin Mode** and enter your PIN.
2. Open **Admin → System**, find **Secrets & Access**, and choose **Your Keys**.
3. To add a secret, give it a name, enter its value and an optional note, then choose **Add Key**. To replace a value, save it under the same name.
4. To remove a secret, choose its **Delete** action and confirm. Deleting your local copy does not revoke it with the service that issued it.

The list shows names and notes, not the saved values. Enter secrets directly into the box's own screen, not into a conversation with your assistant.

The same encrypted Keyman vault also holds system-managed keys, such as the box's Forgejo access token `forgejo_token`. These stay separate from your **Your Keys** list and cannot be read with `keyman secret get` or injected with `keyman secret run`.

## Change your admin password

In **Admin → System → Secrets & Access**, choose **Admin Password**. Enter the current password, your new password, and its confirmation in the screen's fields, then choose **Update Password**. The screen reports whether the update succeeded.

!!! info "What changes and what stays separate"
    This updates your `owner` login (on the device and over SSH), the Keyman admin key store, Sunshine remote desktop, and the [Hermes Dashboard](sign-in.md) together. Sunshine and the dashboard may briefly disconnect when you save.

    Changing your Owner Password also sets or updates your personal vault unlock password (slot 2). Your **Admin PIN** and browser keyring stay separate.

    Keep the physical **Appliance Skeleton Key** sticker on your HomeSI safe. It still unlocks the vault for recovery (slot 0) unless you've flipped the breaker.

To permanently remove sticker recovery on your HomeSI, run `caduceus vault flip-breaker` in a terminal. First, change your Owner Password so it's different from the factory sticker, and read the [recovery warning](../how/keys.md#flip-the-breaker-remove-factory-sticker) before you continue.

!!! tip "A label, not a secret"
    Give a saved key a name that reminds you what uses it, without putting its value in the name or note. See [Your own keys](../how/keys.md) for more about using a named key on your box.

!!! note "For the assistant"
    Call these routes on HomeSI's local Caduceus base URL `http://127.0.0.1:8787/api/v1/...`:

    - List names and notes: `/api/v1/storage/keyman-vault/list-the-user-managed-keys-in-the-secrets-register`
    - Store or replace: `/api/v1/storage/keyman-vault/set-a-named-value-into-the-keyman-vault-with-an-optional-about-note`
    - Remove: `/api/v1/storage/keyman-vault/delete-a-user-managed-key-from-the-keyman-vault-and-secrets-register`
    - Change the admin password: `/api/v1/storage/keyman-vault/set-the-keyman-admin-password-from-an-old-password-to-a-new-password`
    - Related routes: `/api/v1/storage/vault-unlock/open-the-vault-by-its-passphrase-and-mount-it`, `/api/v1/storage/vault-unlock/set-vault-auto-unlock-posture-on-or-off`, `/api/v1/storage/vault/open/unlock`, `/api/v1/storage/vault/policy/read`, `/api/v1/storage/vault/policy/write`, `/api/v1/appliance/exousia-attendance/status-vault-unlock-and-pin-required-in-one-read`

    Changes through those routes require the owner's explicit request and appropriate attendance. The owner enters credentials directly in the box's screen. Never ask for, read back, print, or log secret values, passwords, or PINs.

    Flip the Breaker is command-line only. Explain that sticker recovery is permanently removed, then have the owner run `caduceus vault flip-breaker` themselves in their own terminal. Never run the command, collect credentials, or confirm on their behalf.

    For user-managed (`builtin: false`) keys, use `sudo -n /usr/local/sbin/agathodaimon/cli.py keyman secret run <name> <ENV_VAR> -- <cmd...>` blindly, never `secret get`. The key enters only the child command's `$ENV_VAR`, and stdout and stderr are scrubbed; never see or print secret bytes.

## See also

- [Your own keys](../how/keys.md)
- [Edit Hermes configuration](hermes-config.md)
- [Connect Hermes to Matrix](matrix.md)
