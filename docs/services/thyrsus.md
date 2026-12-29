# Thyrsus: commit with your assistant

!!! note "For the assistant"
    Use this box's local Caduceus base URL: `http://127.0.0.1:8787` on HomeSI, or `http://127.0.0.1:3014` on HomeServer.

    1. Check the connection with `GET <base>/api/v1/thyrsus/forge`. Read `ok`, `forge`, `token_present`, `reachable`, and `firstMissingSignal`; the forge is always `git.home.arpa`.
    2. Propose changes with `POST <base>/api/v1/thyrsus/propose` and JSON body `{"repo": "<abs path>", "message": "<what changed>"}` (optional `"branch"`). Read `ok`, `branch`, `pr_url`, and `firstMissingSignal`.
    3. If `ok` is not true, stop with `firstMissingSignal`.
    4. Show the human `pr_url` when `ok` is true, and wait for them to review the proposal in Forgejo.
    5. Call `POST <base>/api/v1/thyrsus/admit` with JSON body `{"repo": "<abs path>", "pr": <pr number>}` **only** when the human explicitly instructs you this turn to merge this proposal. Read `ok`, `merged_sha`, and `firstMissingSignal`.

    Replace `<abs path>` with the repository's local path on the device where the assistant runs, and `<what changed>` with a short description. On HomeSI, `repo` may live in a `hermes`-owned workspace (never `/home/hermes/.hermes`) or an `owner`-owned workspace. The Forgejo token saved in the website field is encrypted in the Keyman vault, never in a plaintext file. HTTP never returns it; local tools hold it briefly in memory only when needed and clear the temporary exchange.

    **Unix-socket delegation on HomeSI:** when Household PIN mode is enabled, the `hermes` account can call `POST /api/v1/thyrsus/propose` without a PIN over the local Unix socket:

    ```bash
    curl --unix-socket /run/caduceus/staff.sock \
      -H "Content-Type: application/json" \
      -d '{"repo": "<abs path>", "message": "<what changed>"}' \
      http://localhost/api/v1/thyrsus/propose
    ```

    `POST /api/v1/thyrsus/admit` and `POST /api/v1/thyrsus/forge-token` always require PIN authority when PIN mode is on. Never ask for a PIN or token in chat.

## For you

Thyrsus lets your assistant commit changes and open a proposal for you to review.
You decide what gets merged. The proposal includes all changes in the repository.

Thyrsus follows your repository's `origin` remote on `git.home.arpa`, so it works with organization repositories and renamed local folders.
Your commits use your Git author name and email; any missing field uses the matching part of `HomeServer <owner@home.arpa>`.
Proposals need an initialized default branch in Forgejo, usually `main`.
If your repository is empty, make its first commit in Forgejo or push `main` first.

Your starter repository lives on your HomeServer's Forgejo at
[git.home.arpa](https://git.home.arpa). HomeSI uses that same Forgejo, never its own.
On HomeSI, make a token in your HomeServer's Forgejo under **Settings → Applications**.
Paste it into the HomeSI website field **Your HomeServer's Forgejo token**, not into
chat. Saving it keeps it encrypted in the box's vault, never in a plaintext file.
Your assistant can check the connection without showing the token.

Open the `pr_url` your assistant shows you. Review the changes, read diffs, add
comments, or close the proposal on that Forgejo web page. You can merge it there.

Your assistant may merge the proposal only when you explicitly ask it to merge that
proposal in your current conversation. A successful proposal is not permission to merge.

## See also

- [Your own tab](your-own-tab.md)
- [One door for every button](../how/one-door.md)
