# Edit Hermes configuration

Hermes keeps his own account and private folder on your HomeSI. When you sign in over SSH as `owner`, you do not need to log in as `hermes` to change his settings—your box already includes a wrapper command and a passwordless `sudo` rule for the `hermes` account.

```text
owner (SSH) --> /usr/local/bin/hermes (auto sudo -u hermes) --> /home/hermes/.hermes/config.yaml
owner (SSH) --> sudo -u hermes -H <editor> /home/hermes/.hermes/config.yaml
```

## Use `hermes config` (quickest path)

The `/usr/local/bin/hermes` command automatically switches to the `hermes` user for you via `sudo`. From an SSH session as `owner`, run it directly without `sudo`:

```sh
hermes config edit
```

You can also read or change a single setting from the command line:

```sh
hermes config show
hermes config get model.default
hermes config set model.default <model-name>
```

To open `hermes config edit` with a specific editor such as `micro` (if installed), pass `EDITOR` after `sudo` because `sudo` clears environment variables by default:

```sh
sudo -u hermes -H env EDITOR=micro hermes config edit
```

## Edit the file directly with an editor

If you prefer to open the file directly in a terminal editor, run the editor as `hermes` and pass the full `/home/hermes/...` path:

=== "nano (installed by default)"

    ```sh
    sudo -u hermes -H nano /home/hermes/.hermes/config.yaml
    ```

=== "micro (if installed)"

    ```sh
    sudo -u hermes -H micro /home/hermes/.hermes/config.yaml
    ```

!!! warning "Use `/home/hermes/.hermes/...`, not `~/.hermes/...`"
    Although `/home/owner/.hermes` is a symlink to `/home/hermes/.hermes`, your shell expands `~` to `/home/owner` *before* `sudo` switches users. Because `/home/owner` is private (`0700`), the `hermes` account gets `Permission denied` trying to walk through `/home/owner/.hermes`. Always pass `/home/hermes/.hermes/config.yaml` directly when using `sudo -u hermes`.

!!! tip "Avoid editing as `root`"
    Use `sudo -u hermes -H` rather than plain `sudo` (as `root`). Editors that save by writing a temporary file and renaming it can leave `config.yaml` owned by `root:root`, which locks Hermes out of his own file.

## Concurrent runs cap (API server)

The local HTTP API server is off by default on your HomeSI. If you turn it on, Hermes handles up to **10** API runs at a time by default. If all the slots are busy, a request to start another run gets HTTP `429` (`Too many concurrent runs (max N)`). Wait for a run to finish, then try again.

To see the current limit, run:

```sh
hermes config get gateway.api_server.max_concurrent_runs
```

Use `hermes config set gateway.api_server.max_concurrent_runs <number>` to save a different limit. For example, to set the limit to 8:

```sh
hermes config set gateway.api_server.max_concurrent_runs 8
```

If the API server is already running when you change the limit, Hermes restarts it to apply the new setting. Set the limit to `0` to remove the cap. A higher limit lets more runs start at once, but they still share the same hardware and model capacity, so each run may take longer.

## Where Hermes keeps his files

| Path | What it holds |
| --- | --- |
| `/home/hermes/.hermes/config.yaml` | Main Hermes configuration (models, provider, defaults) |
| `/home/hermes/.hermes/.env` | Environment settings for Hermes |
| `/home/hermes/.hermes/profiles/` | Per-profile configuration folders |
| `/usr/local/bin/hermes` | Wrapper that runs Hermes as the `hermes` user automatically |

## Why `owner` cannot open the folder without `sudo`

Hermes enforces strict private permissions (`0700` on `/home/hermes/.hermes` and `0600` on his private files and session databases) whenever he runs. That resets group bits and file ACLs back to private on the next run.

Rather than fighting those resets, your HomeSI keeps `hermes:hermes` ownership intact and grants `owner` passwordless `sudo` to the `hermes` account (`/etc/sudoers.d/caduceus-owner-hermes`), so `hermes config ...` and `sudo -u hermes -H ...` always work without a password.

!!! note "For the assistant"
    On a HomeSI, `HERMES_HOME` is `/home/hermes/.hermes` (`0700 hermes:hermes`) and `/home/hermes/.hermes/config.yaml` is `0600 hermes:hermes`. Never weaken those permissions with `chmod`, `UMask`, or `setfacl`—upstream Hermes resets them to `0700`/`0600` on run.

    - From the `owner` account, `/usr/local/bin/hermes` wraps `sudo -n -H -u hermes -- /usr/local/bin/hermes "$@"`.
    - For direct file access from `owner`, use `sudo -n -u hermes -H <command> /home/hermes/.hermes/config.yaml` (never `~/.hermes/...`, because `hermes` cannot traverse `0700 /home/owner`).
    - Verify the active path with `hermes config path`. Never print or log secrets from `/home/hermes/.hermes/.env` or `auth.json`.
    - Change `gateway.api_server.max_concurrent_runs` with `hermes config set` (default `10`; `0` disables the cap).

## Proactive check-ins

Hermes can check in on your household at times you choose. He quietly looks over what’s available to him and sends a short message to your Matrix chat only when something genuinely needs your attention. If nothing needs attention, you won’t get a message.

Before you turn on check-ins, [connect Hermes to Matrix](matrix.md).

1. In Admin Mode, open **SI → Hermes Assistant → Settings… → Proactive check-ins** and turn it on.
2. Choose **Daily** for every day, **Weekdays** for Monday through Friday, **Weekly** to pick one or more days of the week, or **Monthly** to pick a day from 1 to 28.
3. Choose a time of day and select **Save schedule**.

To stop check-ins, go back to the same settings and turn **Proactive check-ins** off. This removes only the check-in schedule. Your other schedules stay as they are.

## See also

- [Local AI models](local-models.md)
- [Secrets and your vault](secrets-and-vault.md)
- [Ask Hermes for a hand](ask-hermes.md)
