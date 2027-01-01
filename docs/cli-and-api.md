# CLI and API

Use this page to look up what you can ask your box to do from the terminal or through its local API. On the box, start with `caduceus --version` and `caduceus --help`, then use `caduceus help <keyword>` to find the command you need.

!!! note "For the assistant"
    Use `caduceus` as the single front door for appliance CLI and HTTP requests. `agathodaimon` is the staff behind it, not a second customer interface. A non-root `owner` who calls a protected staff command directly gets `exousia-root-or-caduceus-required`.

    Discover the methods and inputs on this box before acting. Get the owner's consent for changes, and have them enter their chosen PIN locally, never in chat. Consent and PIN verification are separate.

## Local addresses

| Box | API base on the box |
| --- | --- |
| HomeServer | `http://127.0.0.1:3014` |
| HomeSI | `http://127.0.0.1:8787` |
| HomeTV | `http://127.0.0.1:8787` |

## Find a command or route

| Look up | Use |
| --- | --- |
| Installed build | `caduceus --version` or `caduceus -V` |
| Available commands | `caduceus --help` shows three bands of help. `caduceus help <keyword>` searches offline; `caduceus <command> --help` shows help for one command. |
| Household configuration | `caduceus config get <key>` reads one public value; `caduceus config show` shows the public configuration. |
| HTTP methods and paths | `GET /api/v1/doors` returns route descriptors under `doors`. |
| This box's features | `GET /api/v1/carapace` shows the active profile and capabilities. |
| Request inputs and results | `GET /api/v1/schema` lists the `intents`. Check the chosen intent before sending a request. |

## Requests, PINs, and receipts

| Look up | Use |
| --- | --- |
| Request envelope | `caduceus.staff.v1` describes a staff request. Use the selected door's schema for its payload; not every HTTP door accepts the same body. |
| CLI PIN (`CliGate`) | When a call requires a PIN, `caduceus` checks it for that call and keeps no CLI session cache. Supply `flags.exousia.pin` in piped stdin JSON or enter the PIN at the `/dev/tty` prompt. Piped PIN input takes precedence. Never pass a PIN in command-line arguments. Without a PIN or a terminal to prompt on, the call refuses with `exousia-pin-required` (exit 2). |
| One configuration value | `caduceus config set <key> <value>` accepts plain strings and JSON. It refuses malformed JSON that starts with `{`, `[`, or `"`. |
| A group of configuration values | `caduceus config patch <object>` takes a strict JSON object. |
| Staff receipt | `caduceus.staff.receipt.v1` reports `ok`; when present, `first_missing_signal` names what was missing and `changed` reports whether anything changed. A refusal or missing receipt is not proof of a change. |

## Examples

Read local health without changing settings:

```sh
caduceus health
```

If you want to change recording detail to level 2, run this on your box. When prompted, type `<your-pin>` (your own PIN, not the placeholder) directly at the terminal; do not add it to the command.

```sh
caduceus config set hyalos.level 2
```

A successful staff receipt can report no change, for example when the requested value was already set. This is a short illustrative receipt:

```json
{"schema":"caduceus.staff.receipt.v1","ok":true,"changed":false}
```

See also [Your PIN](how/pin.md) and [Activity and recording detail](how/activity.md).
