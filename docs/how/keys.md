# Your own keys

Say you have a little script that fetches the morning forecast. It needs an API key, but the script itself doesn't need to carry the secret. Give the key a name like `garden_weather` and keep it in your box's encrypted vault instead of pasting it into a script or a plain-text `.env` file. Think of the vault as a locked drawer: your script keeps the label, not what's inside.

This works the same way on HomeServer, HomeSI, and HomeTV. Your keys live in the same encrypted Keyman vault as system-managed keys, such as the box's Forgejo access token `forgejo_token`. System-managed keys stay separate from your **Your Keys** list and cannot be read with `keyman secret get` or injected with `keyman secret run`. You can see and use only the keys you added.

!!! info "What's happening under the hood"
    When you store a key, your box encrypts it into `/vault/.keys/<name>.key`. Its register keeps the name and optional description, never the secret itself.

    When a script reads a key on the box, the box opens a tiny RAM-only exchange for that one read. It hands the value to the script on standard output and wipes the exchange on exit. The read never writes the secret to disk. No HTTP endpoint returns a secret value.

For a local script, the journey looks like this:

```text
Your script / service ──► staff CLI (agathodaimon/cli.py keyman)
                                  │
                    ┌─────────────┴──────────────┐
                    ▼                            ▼
      encrypted /vault/.keys/<name>.key    RAM-only /mnt/keyexchange
             (stored at rest)                    │
                                                 ▼
                                     stdout ──► your script
                                  (exchange wiped on exit)
```

To store or replace a value, the script sends it to the CLI on standard input; the vault keeps it encrypted at rest. For a read, the exchange leaves no plaintext on disk, and HTTP never returns the secret.

## Everyday Owner Password and vault recovery

You can make your Owner Password your own without giving up your spare key. Changing it updates your owner sign-in and sets or updates your personal vault unlock password (slot 2). The physical **Appliance Skeleton Key** sticker still unlocks the vault for recovery (slot 0) unless you've already flipped the breaker. The local key created on your box for automatic unlock stays untouched (slot 1), and your **Admin PIN** or **Appliance PIN** stays separate.

## Flip the Breaker (Remove Factory Sticker)

You don't need to flip the breaker to change your Owner Password. It's a separate control for when you want to retire the sticker as a way to recover the device. First, change your Owner Password so it's different from the factory sticker. The box checks that your current Owner Password unlocks your personal vault slot before it removes the sticker's recovery slot. It keeps the local auto-unlock key and your personal vault unlock password.

!!! danger "Removing sticker recovery is permanent"
    Your physical **Appliance Skeleton Key** sticker permanently stops working as the system `root` password and as a vault recovery key. **HOMESERVER LLC cannot recover your device if you forget your Owner Password.** Keep your current Owner Password somewhere safe before you continue.

### What Flip the Breaker changes vs. what stays separate

| Scope | What happens |
| --- | --- |
| **Changes — Encrypted vault recovery** | The sticker's recovery slot (LUKS slot 0) is permanently removed. The local auto-unlock key (slot 1) and your personal Owner Password unlock (slot 2) stay in place. |
| **Changes — System `root` password** | The system administrator account uses your Owner Password. |
| **Changes — Internal vault protection** | The box generates a fresh local-only wrapper key (`/root/key/skeleton.key`) and uses it to protect its internal service credential (`service_suite.key`). This is separate from your vault unlock password. |
| **Changes — Configured Backblaze B2 Restic backups (HomeServer)** | The box automatically changes the backup unlock key in place to one derived from your Owner Password. It does not upload your backup data again. |
| **Stays separate — Admin / Appliance PIN** | The PIN that locks the household settings screen does not change. |
| **Stays separate — Internal database roles** | PostgreSQL and MariaDB keep their existing local-only accounts on the box. |
| **Stays separate — HomeServer web app logins** | Forgejo, FileBrowser, Calibre-Web, Navidrome, Piwigo, Transmission, and Vaultwarden keep their own logins. If an app still uses the initial sticker password, change it inside that app. |

On HomeServer, the breaker checks every configured Backblaze B2 bucket first. If any bucket is unreachable at that check, the breaker stops before changing your device. If you haven't configured any buckets, it skips the backup step. The rekey changes only Restic's key records, not the backed-up files. Your Backblaze account still controls bucket retention, hidden file versions, and Object Lock.

If you lose the hardware, the **Owner Password you used to flip the breaker** is what you'll need to unlock the rekeyed Restic backups. You still need access to the Backblaze B2 bucket. Update your offline recovery records yourself; the breaker can't update them for you.

- **HomeServer:** **Admin → Key Management → Flip the Breaker (Remove Factory Sticker)**
- **HomeSI:** **Admin → System → Device Ownership → Flip the Breaker**
- **HomeTV:** **Settings → Keys → Full Ownership → Flip the Breaker…**

If you're ready to remove sticker recovery, enter your current Owner Password on the box's screen and explicitly confirm the permanent change. Enter your PIN on the box if prompted.

## Add, list, or remove a key

=== "On screen"
    Open the keys panel if your box shows it. On HomeServer, look for **Your Keys** under **Admin → Key Management**. On HomeSI and HomeTV, look in **Settings**. If the panel hasn't reached your box yet, use the terminal once the user-managed keys update is installed.

    - **Add or replace:** Give your key a name, enter the value, and add a note if it helps you remember what the key is for. Save under the same name to replace the value. Enter your PIN on the box if prompted.
    - **List:** Open the panel to see your key names and notes. You won't see the values or the box's internal keys.
    - **Remove:** Choose the named key, then confirm **Delete**. Enter your PIN if prompted. This removes the copy on this box; it doesn't revoke the key with the service that issued it.

=== "In a terminal"
    Run these Bash commands in a terminal on the box itself. Use its loopback address, not a network address. Set the local address once for this terminal: use port `3014` on HomeServer or `8787` on HomeSI and HomeTV.

    ```bash
    box_api=http://127.0.0.1:3014  # HomeServer
    # On HomeSI or HomeTV, use box_api=http://127.0.0.1:8787 instead.
    ```

    Adding, replacing, and deleting need your PIN. `<your-pin>` and `<your-secret-value>` are placeholders for what you type at the hidden prompts. Don't put real values in the command or in a file. The JSON goes to `curl` on standard input.

    **Add or replace `garden_weather`:**

    ```bash
    python3 - <<'PY' | curl -q --noproxy '*' --fail-with-body -sS -X POST \
      -H 'Content-Type: application/json' --data-binary @- \
      "$box_api/api/v1/storage/keyman-vault/set-a-named-value-into-the-keyman-vault-with-an-optional-about-note"
    from getpass import getpass
    import json

    print(json.dumps({
        "name": "garden_weather",
        "about": "Morning forecast",
        "value": getpass("Key value: "),
        "flags": {"exousia": {"pin": getpass("Box PIN: ")}},
    }))
    PY
    ```

    **List your keys:** No PIN is needed. The list gives you each key's name and note, if it has one, never its value.

    ```bash
    curl -q --noproxy '*' --fail-with-body -sS -X POST \
      "$box_api/api/v1/storage/keyman-vault/list-the-user-managed-keys-in-the-secrets-register"
    ```

    **Remove `garden_weather`:**

    ```bash
    python3 - <<'PY' | curl -q --noproxy '*' --fail-with-body -sS -X POST \
      -H 'Content-Type: application/json' --data-binary @- \
      "$box_api/api/v1/storage/keyman-vault/delete-a-user-managed-key-from-the-keyman-vault-and-secrets-register"
    from getpass import getpass
    import json

    print(json.dumps({
        "name": "garden_weather",
        "flags": {"exousia": {"pin": getpass("Box PIN: ")}},
    }))
    PY
    ```

## Use a key in your own script

Run your script on the box where you stored the key, from an account that can use `sudo`. The root-only local CLI command `keyman secret get <name>` writes the exact secret bytes, with no JSON wrapper or trailing newline. Both examples hand the value to `./fetch-forecast` on standard input. Replace that program with one you control that reads its key from standard input without printing or saving it.

Reserve `keyman secret get` for root-owned scripts run by people or services; assistants use `keyman secret run` blindly with a trusted child (only stdout and stderr are scrubbed), and use `caduceus` for non-root appliance operations.

=== "Bash"
    ```bash
    #!/usr/bin/env bash
    set +x  # Keep shell tracing from printing the value.
    set -o pipefail
    weather_key=$(sudo /usr/local/sbin/agathodaimon/cli.py keyman secret get garden_weather) || exit 1
    printf '%s' "$weather_key" | ./fetch-forecast
    ```

=== "Python"
    ```python
    import subprocess

    weather_key = subprocess.run(
        ["sudo", "/usr/local/sbin/agathodaimon/cli.py", "keyman", "secret", "get",
         "garden_weather"],
        check=True,
        stdout=subprocess.PIPE,
    ).stdout
    subprocess.run(["./fetch-forecast"], input=weather_key, check=True)
    ```

Bash command substitution removes trailing newline bytes from a value; use the Python example if those bytes matter.

!!! tip "Change the value, not the script"
    When your weather service gives you a new key, replace the value on screen under the same `garden_weather` name. The next time either script runs, it picks up the new value. No script edits needed.

## Run a command with a key (`keyman secret run`)

You can also let the box hand your key directly to one local command, without your script reading the value first:

```bash
sudo /usr/local/sbin/agathodaimon/cli.py keyman secret run garden_weather WEATHER_KEY -- /absolute/path/to/fetch-forecast
```

The runner puts the key in `$WEATHER_KEY` in the child command's environment only and drops back to the invoking user's privileges. It scrubs echoed secret values from the child's standard output and standard error. Replace `/absolute/path/to/fetch-forecast` with a trusted program that reads `WEATHER_KEY` directly from its environment and uses it without printing, saving, or passing it to another process on the command line. The runner cannot control what the child sends to a service.

## Press `--help` on the box

The built-in help is ready when you want to explore, so you don't have to guess options or handle the exchange yourself. These commands show help without changing your vault.

For the staff CLI, start here; the other two commands show the user-key and system/service-key options:

```bash
sudo /usr/local/sbin/agathodaimon/cli.py keyman --help
sudo /usr/local/sbin/agathodaimon/cli.py keyman secret --help
sudo /usr/local/sbin/agathodaimon/cli.py keyman newkey --help
```

The vault binary has its own help, including help for each subcommand. Replace `<subcommand>` with a name such as `newkey` or `export`:

```text
sudo /vault/keyman/keyman --help
sudo /vault/keyman/keyman <subcommand> --help
```

## Rules for integrated scripts

- Keep only the key's label in your script. Never paste secrets into scripts, `.env` files, command-line arguments, URLs, or logs.
- When storing or replacing a secret, pass it on standard input (`stdin`). For local reads of your own keys, use `cli.py keyman secret get <name>` and keep `set +x` in Bash; to hand a key directly to a child command, use `keyman secret run`.
- Let the Keyman CLI manage the RAM-only `/mnt/keyexchange` lifecycle. Never mount or persist it yourself.
- Keep the two namespaces separate: your scripts use **Your Keys** (`keyman secret`); system-managed keys such as `forgejo_token` stay separate in the same encrypted vault.

!!! note "For the assistant"
    - Store or replace: `POST /api/v1/storage/keyman-vault/set-a-named-value-into-the-keyman-vault-with-an-optional-about-note` with `name`, optional `about`, and `value`.
    - List: `POST /api/v1/storage/keyman-vault/list-the-user-managed-keys-in-the-secrets-register`. No PIN; entries contain only `name` and `about`.
    - Delete: `POST /api/v1/storage/keyman-vault/delete-a-user-managed-key-from-the-keyman-vault-and-secrets-register` with `name`.
    - Store and delete require the owner's explicit go-ahead. On loopback, use `flags.exousia.pin`; have the owner use the box's own prompt, never share a PIN or key in chat.
    - Flip the Breaker: `POST /api/v1/storage/keyman-vault/evict-the-factory-skeleton-key-and-flip-the-ownership-breaker`. This is a separate, protected action. Explain the permanent loss of sticker recovery and direct the owner to the on-screen control. The owner enters their current Owner Password and any requested PIN directly on the box's screen and confirms there, never in chat.
    - Discover local CLI options with `cli.py keyman --help` and `/vault/keyman/keyman <subcommand> --help`.
    - Use a user-managed (`builtin: false`) key blindly with `sudo -n /usr/local/sbin/agathodaimon/cli.py keyman secret run <name> <ENV_VAR> -- <cmd...>`. Choose a trusted child that reads `$ENV_VAR` directly from its environment. The runner scrubs echoed values from stdout and stderr only. Never use `secret get`: it is root-only and refused to the assistant. Never see, print, or log secret bytes. HTTP never returns secret values, and system keys stay hidden.
