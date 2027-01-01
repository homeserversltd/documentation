# One door for every button

Ever wondered why a setting you change on your phone shows up the exact same way on your TV, your browser, and your assistant? Behind every screen on your box sits one quiet traffic director named **Caduceus**.

```text
  Your website ────────────┐
  Your TV settings window ─┼──► [ Caduceus ] ──► does the work & answers clearly
  Your assistant ──────────┤    (the one door)
  The command line ────────┘
```

No screen sneaks around the back to change files on its own. Whether you click a button in a browser, tap a setting on your couch, or ask your assistant to check something, every single request walks through that same front door.

## Why that makes life better

- **Every screen agrees.** Because the same program does the work behind every button, a toggle does the exact same thing no matter where you press it.
- **Clear answers, never silent shrugs.** Every time you ask Caduceus to do something, it replies with a straight answer: did it work, or if not, what exact thing was missing?
- **Built just for your box.** Each kind of box (HomeServer, HomeSI, or HomeTV) is built with its own tailored list of features. If a feature does not belong on your box, it is simply not there — keeping your box light, calm, and predictable.

!!! info "What's happening under the hood"
    Think of Caduceus like a well-run post office counter. Every request arrives in the same envelope, gets checked for permission, goes to the right helper in the back room, and comes back with a stamped receipt.

!!! note "For the assistant"
    1. Send each request to `<base>/api/v1/<request path>` on this box's local Caduceus:
        - **HomeSI:** `http://127.0.0.1:8787`
        - **HomeTV:** `http://127.0.0.1:8787`
        - **HomeServer:** `http://127.0.0.1:3014`
    2. Relative `/api/v1/...` paths and `read_url` values returned by manual search append to that local base URL.
    3. On HomeSI and HomeServer, `POST /api/v1/thyrsus/new-tab`, `POST /api/v1/thyrsus/propose`, and `POST /api/v1/thyrsus/admit` accept only same-box calls, over loopback HTTP or the local Unix socket. Do not send a PIN, even when Household PIN mode is on. This does not change PIN protection for saving credentials with `POST /api/v1/thyrsus/forge-token` or for protected vault and system changes. Have the owner enter secrets in the settings form, never in chat.
    4. Read the answer: `ok` reports whether the work succeeded, and `first_missing_signal` names the first missing requirement when it did not.
    5. Use `GET /api/v1/doors` for methods and paths, `GET /api/v1/carapace` for this box’s features, and `GET /api/v1/schema` for request and response details.
    6. At the terminal, start with `caduceus --version` and `caduceus help <keyword>`. Use `caduceus` alone for appliance calls; `agathodaimon` is the staff behind the front door. See [CLI and API](../cli-and-api.md).

## See also

- [Your manual](../index.md)
- [Updates](updates.md)
- [Words used in this manual](../glossary.md)
