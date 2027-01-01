# Thyrsus: commit with your assistant

!!! note "For the assistant"
    Use this box's local Caduceus base URL: `http://127.0.0.1:8787` on HomeSI, or `http://127.0.0.1:3014` on HomeServer.

    1. Check the connection with `GET <base>/api/v1/thyrsus/forge`. Read `ok`, `forge`, `token_present`, `reachable`, and `first_missing_signal`; the forge is always `git.home.arpa`.
    2. Propose changes with `POST <base>/api/v1/thyrsus/propose` and JSON body `{"repo": "<abs path>", "message": "<what changed>"}` (optional `"branch"`). Read `ok`, `branch`, `pr_url`, and `first_missing_signal`.
    3. If `ok` is not true, stop with `first_missing_signal`.
    4. On the household's first proposal, or whenever no standing choice is recorded, stop after `propose`. Show the owner `pr_url` and ask them to choose **review each PR** or **standing full authority** to propose and merge changes without asking each time. Wait for their answer. Record their choice in household memory, follow it on future proposals, and update it whenever they ask to switch.
    5. In **review each PR** mode, show `pr_url` and wait for the owner to merge in Forgejo or explicitly approve you to merge that PR. With **standing full authority**, propose and merge without stopping for per-PR approval. To merge a PR yourself, call `POST <base>/api/v1/thyrsus/admit` with JSON body `{"repo": "<abs path>", "pr": <pr number>}`. Read `ok`, `merged_sha`, and `first_missing_signal`.

    For custom tab repositories (`cartridge-<slug>`), check build status with `GET <base>/api/v1/woodpecker/status?id=<slug>` (read-only, no PIN; Woodpecker status on HomeServer, Forgejo commit status on HomeSI), and read `ok`, `source`, `activation`, `head_sha`, `latest_pipeline`, `commit_status`, `degraded`, `reason`, and `first_missing_signal`.

    If `new-tab` returns `new-tab-seed-unavailable`, tell the owner the local starter template at `/usr/share/homeserver/xenia-seed/template` is missing or unavailable. Stop; never substitute raw HTML or CSS.

    Replace `<abs path>` with the repository's local path on the device where the assistant runs, and `<what changed>` with a short description. On HomeSI, `repo` may live in a `hermes`-owned workspace (never `/home/hermes/.hermes`) or an `owner`-owned workspace. The Forgejo token saved in the website field is encrypted in the Keyman vault, never in a plaintext file. HTTP never returns it; local tools hold it briefly in memory only when needed and clear the temporary exchange.

    `POST /api/v1/thyrsus/new-tab`, `POST /api/v1/thyrsus/propose`, and `POST /api/v1/thyrsus/admit` accept requests only from the same box, over loopback HTTP or the local Unix socket. They do not require Admin PIN approval, even when Household PIN mode is on. Do not send a PIN with these requests. Follow the owner's review choice before merging.

    Of the Thyrsus requests, only `POST /api/v1/thyrsus/forge-token` is PIN-protected. The owner saves that token in **Your Keys**; permission to merge does not grant permission to change the token. Never ask for a PIN or token in chat.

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

1. In Forgejo, open **Settings → Applications**. Give the access token a name, such as `hermes`. Expand **Select permissions** and set both **`repository`** and **`user`** to **Read and Write**. Generate the token and copy it immediately; Forgejo shows it only once. Never paste your Appliance Skeleton Key into the token field.
2. On your HomeSI web screen (`https://si.home.arpa`), choose **Enter Admin Mode**, then go to **Admin → System → Secrets & Access → Your Keys → Your HomeServer's Forgejo token**.
3. Paste the token into **New Key Value** and **Verify New Key Value**, then press **Save**. Never paste it into chat.

These three tokens do different jobs. None is your Forgejo sign-in password.

| Token | Where it goes | When you need it |
| --- | --- | --- |
| **Your HomeServer's Forgejo token** | Create it as `owner` on `git.home.arpa` and save it in **Your Keys** on HomeSI. | Required to build your first tab with Hermes on HomeSI. |
| **`FORGEJO_TOKEN`** | A repository secret in Woodpecker on `ci.home.arpa`. | HomeServer adds it during `new-tab` when automatic build setup succeeds. Add it yourself only if you need the manual setup. |
| **Woodpecker agent token** | Save it in **Your Keys** on HomeSI only if you pair that box as a build helper. | Optional; the HomeServer can build the tab itself. |

HomeSI saves the access token in its encrypted vault. Your assistant can check the connection without showing the token.

Open the pull request link your assistant gives you. In Forgejo you can read the changes,
leave a comment, merge the proposal, or close it without merging.

When your assistant shares its first proposal, it will ask how you want to handle reviews.
You can review each proposal and merge it in Forgejo or ask your assistant to merge that one.
Or tell your assistant once that it has full authority to propose and merge changes for you
without asking each time. It will remember your choice, and you can change your mind anytime.

After your custom tab's first pull request is merged, [Woodpecker](https://ci.home.arpa) builds a Release. Follow [Your own tab](your-own-tab.md) to check that it's ready, then install it once on your [HomeServer](https://home.arpa) through **Admin Mode → `+` → Add a tab → Install a custom tab**.

## See also

- [One door for every button](../how/one-door.md)
