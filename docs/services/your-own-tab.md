# Your own tab, built and updated by your HomeServer

Make a tab for something your household uses, like a garden checklist. A **cartridge** is the small app your HomeServer installs and runs as a tab. **`xenia-kit`** is the set of ready-made cards, buttons, and other parts that make the tab look and feel like the rest of your HomeServer. You can also point a tab at a service you already run by giving its unit and port; in that case the HomeServer only displays it.

Open **Admin Mode** on your HomeServer and look for the pre-installed **Test tab**. It's the kit's visual catalog: browse the examples to see how each part looks and behaves. You don't need to build or activate the Test tab to use it.

!!! note "For the assistant"
    Before proposing a change, check each request against [Keep your tab light](#keep-your-tab-light). If a read request writes to disk, or the tab writes a test file to probe permissions, tell the owner and fix it first. Push changes directly to `main` only if the owner explicitly asks for that action.

    **Start:** Use the local Caduceus base URL (`http://127.0.0.1:8787` on HomeSI or `http://127.0.0.1:3014` on HomeServer). Check `GET <base>/api/v1/thyrsus/forge` as described in [Thyrsus](thyrsus.md). On request, call `POST <base>/api/v1/thyrsus/new-tab` with `{"id": "<slug>", "into": "<abs folder>", "display": "<optional>"}`. Read `ok`, `repo_url`, `path`, `next`, `first_missing_signal`, `ci_activated`, and `ci_reason`.

    - `new-tab-seed-unavailable`: Tell the owner the local starter template at `/usr/share/homeserver/xenia-seed/template` is missing or unavailable. Stop; never fall back to raw HTML or CSS.
    - `new-tab-into-invalid`: Check the parent folder. On HomeSI, use an `owner`- or `hermes`-owned workspace. Never use `/home/hermes/.hermes` or put a `hermes` workspace under `/home/owner`.
    - For any other unsuccessful `new-tab`, stop and report `first_missing_signal`.
    - On success, show `repo_url` and follow `next`. If `ci_activated: false`, report `ci_reason` and use [Turn on automation](#turn-on-automation) as directed by `next`. `ci_activated: true` confirms setup, not a successful build. HomeSI asks HomeServer to activate the repository and seed `FORGEJO_TOKEN`; it never needs HomeServer's Woodpecker admin token.

    **Every custom HomeServer tab created via Thyrsus MUST render its UI exclusively through `xenia-kit` Rust builders, without exception.** Never hand-write raw custom card HTML or bespoke CSS stylesheets or overrides. Keep the template's `static/pack.css` minimal, scope its rules to `[data-pane-panel="<id>"]`, and use only the kit's allowed theme variables.

    **Builder quick-index:** Start with `/usr/share/homeserver/xenia-seed/vendor/xenia-kit/src/lib.rs` and `xenia_kit::test_tab()` for examples. Use the Test tab in HomeServer Admin Mode as the live visual catalog. Open other source files only for the fields of a builder you've already named.

    - `composite::PaneFrame` — the tab's outer layout.
    - `composite::BubbleCard` — a card for related content.
    - `composite::{StatTile, StatTileToggle}` — an at-a-glance value, optionally with a toggle.
    - `composite::SettingRows` — rows of settings and controls.
    - `composite::DetailSheet` — details of one item.
    - `composite::SubTabs` — sections within the same tab.
    - `ux::{Button, Input, Select}` — actions and individual fields.
    - `ux::{Form, Dialog}` — grouped fields and prompts.
    - `ux::{ActionRow, Table, Badge}` — grouped actions, tabular data, and status labels.
    - `explain_dot!` — the small information control beside a label.

    **Verify before proposing:** From the returned `path`, run `CARGO_NET_OFFLINE=true cargo build --frozen`. Never add unvendored crates to `Cargo.toml`, fetch packages from the internet, or hand-edit `Cargo.lock` offline. Start the compiled binary locally; verify that `xenia_kit::theme::lint` passes at startup and both `GET /fragment` and `GET /health` return `200 OK`. Fix any failure before `POST /api/v1/thyrsus/propose`.

    **Review and merge:** On the household's first proposal, or if no standing choice is recorded, stop after `propose` succeeds. Show `pr_url` and ask the owner to choose **review each PR** or **standing full authority** for custom-tab proposals and merges. Wait for an answer. Record it in household memory, honor it on later changes, and update it whenever the owner asks to switch. In review mode, the owner merges in Forgejo or explicitly approves that one merge. With standing full authority, use `POST /api/v1/thyrsus/admit` without asking again for each PR. Call `new-tab`, `propose`, and `admit` only on the same box, over loopback or the local Unix socket, without a PIN. Never ask for a PIN or token in chat.

    **Check the Release:** After the merge, check `GET <base>/api/v1/woodpecker/status?id=<slug>` and read `ok`, `source`, `activation`, `head_sha`, `latest_pipeline`, `commit_status`, `degraded`, `reason`, and `first_missing_signal`. HomeServer uses Woodpecker when available; HomeSI or a HomeServer fallback uses Forgejo commit status. Match the build and Release to the merged commit. `ok` alone does not mean the build passed. Show the owner the build and confirm that the matching Forgejo Release is ready before handing off installation. Standing merge authority does not cover first-time installation; the owner installs the tab.

## Build a custom tab with Hermes (Day 1)

1. **Connect HomeSI to Forgejo.** If you're asking Hermes on HomeSI, follow [Thyrsus](thyrsus.md) to make and save your HomeServer's Forgejo token first.
2. **Ask Hermes.** Try “Make a tab called Garden with a checklist for watering.” Hermes makes a private repository for your tab and starts from the local template. HomeServer sets up builds with Woodpecker; you don't have to pair HomeSI as a build helper. If Hermes says setup didn't finish, see [Turn on automation](#turn-on-automation).
3. **Review the first proposal.** Hermes shares a pull request (PR), a link to the changes it wants to make. Choose whether to review each PR or give Hermes standing authority to propose and merge custom-tab changes for you. In review mode, merge in Forgejo or tell Hermes to merge that PR. You can change this choice anytime.
4. **Check your build.** After the merge, open [Woodpecker](https://ci.home.arpa), sign in with your Forgejo `owner` account, and check that the build for the merged change passed and its Release is ready in Forgejo. Or ask Hermes “Is the release build done?”
5. **Install your tab once on HomeServer.** Open [home.arpa](https://home.arpa) and choose **Admin Mode → `+` → Add a tab → Install a custom tab**. Paste the repository address (`https://git.home.arpa/owner/cartridge-<name>`, for example `https://git.home.arpa/owner/cartridge-weather`) into **Git repository link** and press **Install tab**. Your HomeServer checks the Release before installing it.

## Day-2 updates

Ask Hermes for the change you want. Once the pull request is merged under your review choice, Woodpecker builds a new Release. After the build succeeds, HomeServer installs the new version on its next scheduled update if automatic updates are on. To apply it now, go to **Admin → Updates** on HomeServer and run an update. Don't reinstall the tab.

## Troubleshooting

- **Can't create the repository or open a pull request?** Check that the Forgejo token saved in HomeSI **Your Keys** has **Read and Write** for both **`repository`** and **`user`**. For the initial Forgejo sign-in, use the Appliance Skeleton Key from your **HomeServer**, not HomeSI. Don't paste the key or token into chat.
- **Certificate warning at `git.home.arpa` or `ci.home.arpa`?** On your home network, install and trust your HomeServer's **House Certificate** from **Admin → Install Certificate** on the device you're browsing from. If the warning is unexpected or persists after installation, stop before entering credentials.
- **Build still running or failed?** Open the run for your merged change at [ci.home.arpa](https://ci.home.arpa). Wait if it's still running. If it failed, share the failure message, not any credentials, with Hermes and ask it to fix the problem. Install only when the matching Release is ready.
- **Hermes is struggling with the code?** Try a smaller change first. The starter local model can need help with bigger tasks. See **Local AI models** in the HomeSI manual, or connect a stronger cloud model in the **Hermes Dashboard**.

## Advanced: Build and package a custom tab by hand

Copy the contents of `/usr/share/homeserver/xenia-seed/template/`, including the hidden `.cargo/config.toml` and `.woodpecker.yml` files, into a new `cartridge-<id>` repository on your [Forgejo](https://git.home.arpa). Keep `main` as its branch. The Rust packages are already on your appliance in `/usr/share/homeserver/xenia-seed/vendor`.

In the copied files, replace `@@XENIA_PACKAGE_NAME@@` with your repository name (such as `cartridge-garden`) and `@@XENIA_TAB_ID@@` with your short tab name (`garden`). Rename `Cargo.toml.in` and `Cargo.lock.in` to `Cargo.toml` and `Cargo.lock`. In `cartridge.json`, set the id, display name, and paths to match your tab. Set `source.release_repo` to your Forgejo account and repository, such as `owner/cartridge-garden`, and keep `source.ref` set to `main`. Commit `Cargo.lock` and keep the copied Cargo configuration so builds use the included packages.

If you're online and curious, the public [Test tab example](https://github.com/homeserversltd/xenia-hello-world-example) and [xenia-kit guide](https://github.com/homeserversltd/xenia-kit) are handy references. Neither is needed for your build.

### Keep your tab light

Your HomeServer asks your tab for its health and redraws it often. In your README, give each request one line explaining what it reads, what it writes, and what it holds in memory. Use that list to spot work the tab doesn't need to do.

- **A question writes nothing.** `/health`, `/fragment`, `/events` and every page view only read. Answer them from memory or from a quick read, never by writing a file.
- **Never write a test file to check whether you can write.** Don't create and delete a file on a drive just to see if it works. When your tab really saves something, that save tells you whether the drive is writable: if it fails, report it by name on that job, remember the result, and show it in health. Until the first real save, show it as unknown.
- **Leave the owner's data drives alone.** Put your tab's own settings, logs and job lists in its own state folder. A data drive such as `/mnt/nas` gets only the files the owner asked for, like a downloaded video, and nothing else. Even an empty file changes the drive and can wake it.
- **Save only what changed.** Write the smallest file that holds the change, and don't rewrite everything for one setting.
- **Read only what the answer needs.** Don't scan a whole folder or file to answer about one item.
- **Put a limit on everything kept in memory.** Every cache, list or queue gets a maximum size and drops old entries.
- **Let timers sleep until they are due.** A daily job waits for its time instead of waking every few seconds to check the clock.

### Turn on automation

When Hermes creates a tab, HomeServer normally activates its repository in Woodpecker and adds the `FORGEJO_TOKEN` repository secret. If you made the repository by hand or Hermes says automatic setup didn't finish, open [Woodpecker](https://ci.home.arpa), sign in with Forgejo, and activate the cartridge repository if needed. If the secret is missing, create a separate Forgejo access token under **Settings → Applications** with repository **Read and Write** permission to publish Releases. Copy it once and save it as `FORGEJO_TOKEN` in that Woodpecker repository's **Secrets**. Never put it into the repository or chat. Only activate repositories and changes you trust: build commands run directly on the chosen box, not inside a container.

If `main` was pushed before builds were enabled, the earlier push won't start a build by itself. After manual setup, push a new change to `main` or merge a proposal into `main` to start the first build.

### The build pipeline

Use `/usr/share/homeserver/xenia-seed/template/.woodpecker.yml` as the repository's `.woodpecker.yml`, alongside `Cargo.lock` and the template's `.cargo/config.toml`. On a push to `main`, the local x86-64 runner uses its system `cc`, `cargo`, and `rustc` and sets `CARGO_NET_OFFLINE=true` to build against `/usr/share/homeserver/xenia-seed/vendor`. When the dependency pins match it builds with `--frozen`; when they differ it syncs the Cargo manifest, source configuration, and lockfile offline in the build checkout and builds with `--offline`. It does not change your repository. Publishing the Release needs a trusted connection to your household Forgejo at `https://git.home.arpa`, not internet access.

### Optional: build on a paired HomeSI

If you paired a HomeSI as a build helper (see **Build helper (Woodpecker)** in the HomeSI manual), uncomment the runner labels in `.woodpecker.yml` (`labels: { household: homesi }`). Leave them commented out to build on HomeServer.

## See also

- [Thyrsus: commit with your assistant](thyrsus.md)
- [Add or Remove a Portal](../admin/portals.md)
