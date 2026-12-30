# Thyrsus: commit with your assistant

!!! note "For the assistant"
    Use this box's local Caduceus base URL: `http://127.0.0.1:8787` on HomeSI, or `http://127.0.0.1:3014` on HomeServer.

    1. Check the connection with `GET <base>/api/v1/thyrsus/forge`. Read `ok`, `forge`, `token_present`, `reachable`, and `firstMissingSignal`; the forge is always `git.home.arpa`.
    2. Propose changes with `POST <base>/api/v1/thyrsus/propose` and JSON body `{"repo": "<abs path>", "message": "<what changed>"}` (optional `"branch"`). Read `ok`, `branch`, `pr_url`, and `firstMissingSignal`.
    3. If `ok` is not true, stop with `firstMissingSignal`.
    4. On the household's first proposal, or whenever no standing choice is recorded, stop after `propose`. Show the owner `pr_url` and ask them to choose **review each PR** or **standing full authority** to propose and merge changes without asking each time. Wait for their answer. Record their choice in household memory, follow it on future proposals, and update it whenever they ask to switch.
    5. In **review each PR** mode, show `pr_url` and wait for the owner to merge in Forgejo or explicitly approve you to merge that PR. With **standing full authority**, propose and merge without stopping for per-PR approval. To merge a PR yourself, call `POST <base>/api/v1/thyrsus/admit` with JSON body `{"repo": "<abs path>", "pr": <pr number>}`. Read `ok`, `merged_sha`, and `firstMissingSignal`.

    For custom tab repositories (`cartridge-<slug>`), check build status with `GET <base>/api/v1/woodpecker/status?id=<slug>` (read-only, no PIN; Woodpecker status on HomeServer, Forgejo commit status on HomeSI), and read `ok`, `source`, `activation`, `head_sha`, `latest_pipeline`, `commit_status`, `degraded`, `reason`, and `firstMissingSignal`.

    Replace `<abs path>` with the repository's local path on the device where the assistant runs, and `<what changed>` with a short description. On HomeSI, `repo` may live in a `hermes`-owned workspace (never `/home/hermes/.hermes`) or an `owner`-owned workspace. The Forgejo token saved in the website field is encrypted in the Keyman vault, never in a plaintext file. HTTP never returns it; local tools hold it briefly in memory only when needed and clear the temporary exchange.

    **Unix-socket delegation on HomeSI:** when Household PIN mode is enabled, the `hermes` account can call `POST /api/v1/thyrsus/propose` without a PIN over the local Unix socket:

    ```bash
    curl --unix-socket /run/caduceus/staff.sock \
      -H "Content-Type: application/json" \
      -d '{"repo": "<abs path>", "message": "<what changed>"}' \
      http://localhost/api/v1/thyrsus/propose
    ```

    `POST /api/v1/thyrsus/admit` and `POST /api/v1/thyrsus/forge-token` always require PIN authority when PIN mode is on, including over the Unix socket. Standing full authority does not bypass this requirement. Never ask for a PIN or token in chat.

## For you

Thyrsus lets your assistant commit changes and open a proposal for you to review.
You decide what gets merged. The proposal includes all changes in the repository.

Thyrsus follows your repository's `origin` remote on `git.home.arpa`, so it works with organization repositories and renamed local folders.
Your commits use your Git author name and email; any missing field uses the matching part of `HomeServer <owner@home.arpa>`.
Proposals need an initialized default branch in Forgejo, usually `main`.
If your repository is empty, make its first commit in Forgejo or push `main` first.

Your starter repository lives on your HomeServer's Forgejo. HomeSI uses that same Forgejo, never its own.

On your HomeSI, open [git.home.arpa](https://git.home.arpa) and sign in as `owner`.
The initial password is **your HomeServer's Appliance Skeleton Key**, printed on the sticker on your HomeServer, not your HomeSI.
If you changed your Forgejo password, use the one you chose instead.

1. In Forgejo, open **Settings → Applications** and create an access token.
2. In Noesis on your HomeSI, choose **Enter Admin Mode**, then go to **Admin → System → Secrets & Access → Your Keys → Your HomeServer's Forgejo token**.
3. Paste the token into **New Key Value** and **Verify New Key Value**, then press **Save**. Never paste it into chat.

The Forgejo access token is separate from your Forgejo sign-in password and the Woodpecker agent token.
HomeSI saves the access token in its encrypted vault. Your assistant can check the connection without showing the token.

Open the `pr_url` your assistant shows you. Review the changes, read diffs, add
comments, or close the proposal on that Forgejo web page. You can merge it there.

When your assistant shares its first proposal, it will ask how you want to handle reviews.
You can review each proposal and merge it in Forgejo or ask your assistant to merge that one.
Or tell your assistant once that it has full authority to propose and merge changes for you
without asking each time. It will remember your choice, and you can change your mind anytime.

## See also

- [Your own tab](your-own-tab.md)
- [One door for every button](../how/one-door.md)
