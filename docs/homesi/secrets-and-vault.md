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

!!! info "Keep the recovery path safe"
    This changes the owner account password and the system encryption vault password. Your unit's original skeleton key is on the sticker placed on the unit; keep the unit and sticker somewhere trusted. The Hermes Dashboard has a separate password control described in [Sign in to your Hermes Dashboard](sign-in.md).

!!! tip "A label, not a secret"
    Give a saved key a name that reminds you what uses it, without putting its value in the name or note. See [Your own keys](../how/keys.md) for more about using a named key on your box.

!!! note "For the assistant"
    List names and notes with `storage/keyman-vault/list-the-user-managed-keys-in-the-secrets-register`; store or replace with `storage/keyman-vault/set-a-named-value-into-the-keyman-vault-with-an-optional-about-note`; remove with `storage/keyman-vault/delete-a-user-managed-key-from-the-keyman-vault-and-secrets-register`. Change the admin password with `storage/keyman-vault/set-the-keyman-admin-password-from-an-old-password-to-a-new-password`. Related routes: `keyman/admin-password`, `keyman/secret`, `storage/vault/status`, `storage/vault/unlock`, `storage/vault/auto-decrypt`, `storage/vault/policy/read`, `storage/vault/policy/write`. Mutations require the owner's explicit request and appropriate attendance. The owner enters credentials directly in the box's screen. Never ask for, read back, print, or log secret values, passwords, or PINs.

    For user-managed (`builtin: false`) keys, use `sudo -n /usr/local/sbin/agathodaimon/cli.py keyman secret run <name> <ENV_VAR> -- <cmd...>` blindly, never `secret get`. The key enters only the child command's `$ENV_VAR`, and stdout and stderr are scrubbed; never see or print secret bytes.

## See also

- [Your own keys](../how/keys.md)
- [Edit Hermes configuration](hermes-config.md)
- [Connect Hermes to Matrix](matrix.md)
