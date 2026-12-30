# Your own tab, built and updated by your HomeServer

Build your own tab as a Rust cartridge in the HomeServer's look; the HomeServer runs it for you. Or point a tab at a service you already run by giving its unit and port; you run that service and the HomeServer only displays it.

The Test tab puts every xenia-kit part on one page and is the example you can copy to make your own tab. When the Test tab is present, healthy and up to date, it shows that the guest tab system is working.

If you want to build the Test tab itself, open [Woodpecker](https://ci.home.arpa), sign in with your Forgejo account and activate `cartridge-test`. You don't need to do that to start a new tab with Hermes.

!!! note "For the assistant"
    Show the person the Woodpecker run and the tab. Push to `main` only when the person asked for that change. Before you suggest a change to a tab, read every request it answers against "Keep your tab light" below; if a request writes to disk, or the tab makes a test file anywhere, tell the person and fix that first.

    When the person asks for a new tab, call `POST /api/v1/thyrsus/new-tab` on this box's local Caduceus base URL (`http://127.0.0.1:8787` on HomeSI, or `http://127.0.0.1:3014` on HomeServer) with JSON body `{"id": "<slug>", "into": "<abs folder>", "display": "<optional>"}`. Read `ok`, `repo_url`, `path`, `next`, `firstMissingSignal`, and the optional fields `ci_activated` and `ci_reason`. If `ok` is not true, stop with `firstMissingSignal`.

    With Woodpecker set up, HomeServer tries to activate the repository and add its `FORGEJO_TOKEN` secret. HomeSI asks HomeServer to do both over the home network; HomeSI does not need HomeServer's Woodpecker admin token. `ci_activated: true` confirms setup on either box, not that the build passed. If Woodpecker needs a first commit before it can activate the repository, the service pushes `main`, retries setup, and resends the build notification. Show the owner `repo_url` and follow `next`. Only if `ci_activated` is false, report `ci_reason` and use the manual Woodpecker steps below. If the first push already happened, trigger the first build with a new push to `main` after setting the secret, or propose a change and follow the owner's review choice before merging it into `main`.

    **Every custom HomeServer tab created via Thyrsus MUST render its UI exclusively through `xenia-kit` Rust builders, without exception.** Use `xenia_kit::ux::*` and `xenia_kit::composite::*` for cards, stat tiles, rows, badges, buttons, sections, and tabs. **Never hand-write raw custom card HTML or bespoke CSS stylesheets or overrides.**

    Before writing UI code, inspect the vendored crate at `/usr/share/homeserver/xenia-seed/vendor/xenia-kit/src/` for exact builder signatures and read `xenia_kit::test_tab()` for examples. Both are available locally; no internet access is needed.

    Keep the template's `static/pack.css` minimal. Scope every rule to `[data-pane-panel="<id>"]`, using the tab's ID. Use only `xenia-kit` theme variables; do not declare or reference any `--*` property outside the kit's author face (its list of allowed theme variables).

    Build the tab in the new folder. Before calling `POST /api/v1/thyrsus/propose` for any change, run the compiled binary locally and verify that it passes `xenia_kit::theme::lint` at startup and returns `200 OK` to `GET /fragment` and `GET /health`. If any check fails, fix it before proposing.

    On the household's first Thyrsus proposal, or whenever no standing choice is recorded, stop after `POST /api/v1/thyrsus/propose` succeeds. Show the owner `pr_url` and ask them to choose **review each PR** or **standing full authority** to propose and merge changes without asking each time. Wait for their answer. Record their choice in household memory, follow it on future proposals, and update it whenever they ask to switch.

    In **review each PR** mode, show `pr_url` and wait for the owner to merge in Forgejo or explicitly approve you to merge that PR. With **standing full authority**, propose and merge without stopping for per-PR approval. Use `POST /api/v1/thyrsus/admit` to merge the PR. Never ask for a PIN or token in chat.

    Merging a PR does not install a new tab. When its first Release is ready, tell the owner to turn on **Admin Mode** on their HomeServer, press **`+`**, and choose **Add a tab**. Under **Install a custom tab**, have them paste `repo_url` into **Git repository link** and press **Install tab**. The owner does this first-time installation even if you have standing authority to merge PRs.

    On HomeSI, `into` may be a `hermes`-owned workspace folder (never `/home/hermes/.hermes`) or an `owner`-owned workspace folder. Call `new-tab`, `propose`, and `admit` on the same box over loopback HTTP or the local Unix socket. None needs a PIN, even when Household PIN mode is on. See [Thyrsus](thyrsus.md) for the proposal and merge requests.

    Before asking the owner to merge or install a custom tab, check its build with `GET <base>/api/v1/woodpecker/status?id=<slug>`. This read-only call needs no PIN: use `http://127.0.0.1:8787` on HomeSI or `http://127.0.0.1:3014` on HomeServer. Read `ok`, `source`, `activation`, `head_sha`, `latest_pipeline`, `commit_status`, `degraded`, `reason`, and `firstMissingSignal`. The `source` is `"woodpecker"` on HomeServer when Woodpecker status is available, and `"forgejo"` on HomeSI or when HomeServer falls back to Forgejo. Check that the reported status is for the commit you mean to review; `ok` alone does not mean the build passed.

## Make your cartridge

Your assistant can make the repository for you. Ask it for a new tab and give the tab a short name, such as `garden`. It creates `cartridge-garden` in your [Forgejo](https://git.home.arpa), copies the Test tab into it with your tab's name filled in, and pushes `main`. On a HomeSI, first put your HomeServer's Forgejo token in place as [Thyrsus](thyrsus.md) describes.

With Woodpecker set up, your HomeServer turns on builds and adds the token Woodpecker needs to publish them. If Hermes is running on HomeSI, it asks your HomeServer to do that over your home network. You don't need to pair HomeSI as a build helper for this to work. If Hermes says automatic setup didn't finish, follow **Turn on automation** below.

When the first Release is ready, turn on **Admin Mode** on your HomeServer, press **`+`**, and choose **Add a tab**. Under **Install a custom tab**, paste the repository link your assistant gave you into **Git repository link** and press **Install tab**.

To make it by hand instead: copy the contents of `/usr/share/homeserver/xenia-seed/template/`, including the hidden `.cargo/config.toml` and `.woodpecker.yml` files, into a new `cartridge-<id>` repository on your [Forgejo](https://git.home.arpa). Keep `main` as its branch. The Rust packages are already on your appliance in `/usr/share/homeserver/xenia-seed/vendor`, so you don't need to fetch anything from the internet.

In the copied files, replace `@@XENIA_PACKAGE_NAME@@` with your repository name (such as `cartridge-garden`) and `@@XENIA_TAB_ID@@` with your short tab name (`garden`). Rename `Cargo.toml.in` and `Cargo.lock.in` to `Cargo.toml` and `Cargo.lock`. In `cartridge.json`, set the id, display name and paths to match your tab. Set `source.release_repo` to your Forgejo account and repository, such as `yourname/cartridge-garden`, and keep `source.ref` set to `main`. Commit `Cargo.lock` and keep the copied Cargo configuration so builds use the included packages.

If you're online and curious, the public [Test tab example](https://github.com/homeserversltd/xenia-hello-world-example) and [xenia-kit guide](https://github.com/homeserversltd/xenia-kit) are handy references. Neither is needed for your build.

## Keep your tab light

Your HomeServer asks your tab for its health and redraws it often, so every request costs something each time. Build it around three costs: what it reads, what it writes, and what it keeps in memory. Making one of them smaller usually makes another bigger. Choose which costs you will pay, and write that down in your README under a `RUM` heading (read, update, memory), one line for each request your tab answers.

- **A question writes nothing.** `/health`, `/fragment`, `/events` and every page view only read. Answer them from memory or from a quick read, never by writing a file.
- **Never write a test file to check whether you can write.** Don't create and delete a file on a drive just to see if it works. When your tab really saves something, that save tells you whether the drive is writable: if it fails, report it by name on that job, remember the result, and show it in health. Until the first real save, show it as unknown.
- **Leave the owner's data drives alone.** Put your tab's own settings, logs and job lists in its own state folder. A data drive such as `/mnt/nas` gets only the files the owner asked for, like a downloaded video, and nothing else. Even an empty file changes the drive and can wake it.
- **Save only what changed.** Write the smallest file that holds the change, and don't rewrite everything for one setting.
- **Read only what the answer needs.** Don't scan a whole folder or file to answer about one item.
- **Put a limit on everything kept in memory.** Every cache, list or queue gets a maximum size and drops old entries.
- **Let timers sleep until they are due.** A daily job waits for its time instead of waking every few seconds to check the clock.

## Turn on automation

New HomeServers come with Woodpecker. If you made the repository by hand or your assistant says build setup is still needed, open [Woodpecker](https://ci.home.arpa) from your service links, sign in with Forgejo, and activate your cartridge repository. In Forgejo, open **Settings → Applications**, create an access token with repository write permission for Releases, and copy it once. In that Woodpecker repository's **Secrets**, add `FORGEJO_TOKEN` with that value; do not put the token in the repository or chat. Only activate repositories and changes you trust: the runner executes their commands directly on whichever box builds the tab, without a container to isolate them.

If you pushed `main` before turning on builds, the earlier push won't start a build by itself. After saving the secret, push a new change to `main` or merge a proposal into `main` to start the first build.

## Add the pipeline

The offline template already includes this `.woodpecker.yml`. Keep it at the repository root, alongside `Cargo.lock` and the template's `.cargo/config.toml`. The local runner uses its system `cc`, `cargo`, and `rustc` on x86-64. Cargo builds with `CARGO_NET_OFFLINE=true` and `cargo build --release --frozen`, using the packages in `/usr/share/homeserver/xenia-seed/vendor` without changing the lockfile. Publishing the Release needs a trusted connection to your household Forgejo at `https://git.home.arpa`, not to the internet.

```yaml
when:
  event: push
  branch: main

# To offload builds to a paired HomeSI build helper, uncomment:
# labels:
#   household: homesi

steps:
  - name: build-and-release
    image: bash
    environment:
      FORGEJO_TOKEN:
        from_secret: FORGEJO_TOKEN
    commands:
      - |
        set -eu
        if [ "$(uname -m)" != x86_64 ]; then
          printf '%s\n' 'This pipeline needs an x86_64 runner' >&2
          exit 1
        fi
        if ! command -v cc >/dev/null 2>&1; then
          printf '%s\n' 'This pipeline needs a C compiler (cc) on the runner' >&2
          exit 1
        fi
        if ! command -v cargo >/dev/null 2>&1 || ! command -v rustc >/dev/null 2>&1; then
          printf '%s\n' 'Missing cargo or rustc: use the Debian 13 system toolchain on the local runner' >&2
          exit 1
        fi
        if [ ! -d /usr/share/homeserver/xenia-seed/vendor ]; then
          printf '%s\n' 'Missing /usr/share/homeserver/xenia-seed/vendor on the local runner' >&2
          exit 1
        fi
        export CARGO_NET_OFFLINE=true
        (
          unset FORGEJO_TOKEN
          CARTRIDGE_SOURCE_SHA="$CI_COMMIT_SHA" cargo build --release --frozen
        )
        python3 - <<'PY'
        import datetime
        import hashlib
        import json
        import os
        import pathlib
        import re
        import urllib.error
        import urllib.parse
        import urllib.request

        owner = os.environ['CI_REPO_OWNER']
        repo = os.environ['CI_REPO_NAME']
        sha = os.environ['CI_COMMIT_SHA']
        token = os.environ['FORGEJO_TOKEN']
        if not re.fullmatch(r'cartridge-[a-z0-9][a-z0-9-]*', repo) or not re.fullmatch('[0-9a-f]{40}', sha):
            raise SystemExit('Expected a cartridge repository and a full source SHA')
        api = 'https://git.home.arpa/api/v1/repos/' + '/'.join(
            urllib.parse.quote(part, safe='') for part in (owner, repo)) + '/releases'
        binary_name = repo + '-x86_64'
        binary = pathlib.Path('target/release', repo).read_bytes()
        digest = hashlib.sha256(binary).hexdigest()
        manifest = json.loads(pathlib.Path('cartridge.json').read_text())
        manifest['source'].update({'release_repo': owner + '/' + repo, 'ref': 'main'})
        manifest['content_inventory_digest'] = digest
        flag = {'schema': 'estate.release-flag.v1', 'component': repo,
                'source_sha': sha, 'sha256': digest,
                'flagged_at': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
                'pipeline_url': os.environ['CI_PIPELINE_URL']}

        def encoded(value):
            return (json.dumps(value, indent=2) + '\n').encode()

        pathlib.Path('.release').mkdir(exist_ok=True)
        pathlib.Path('.release/cartridge.json').write_bytes(encoded(manifest))

        class SameForge(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, req, fp, code, msg, headers, newurl):
                target = urllib.parse.urlsplit(urllib.parse.urljoin(req.full_url, newurl))
                if target.scheme != 'https' or target.netloc != 'git.home.arpa':
                    raise RuntimeError('Release redirect left your Forgejo')
                return super().redirect_request(req, fp, code, msg, headers, newurl)

        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), SameForge())

        def request(method, url, data, content_type):
            headers = {'Authorization': 'token ' + token, 'Content-Type': content_type,
                       'Accept': 'application/json'}
            req = urllib.request.Request(url, data=data, headers=headers, method=method)
            with opener.open(req, timeout=180) as response:
                return json.loads(response.read())

        try:
            existing = request('GET', api + '/tags/sha-' + sha, None, 'application/json')
        except urllib.error.HTTPError as exc:
            if exc.code != 404:
                raise
            existing = None
        assets = {binary_name: binary,
                  binary_name + '.sha256': (digest + '  ' + binary_name + '\n').encode(),
                  'cartridge.json': encoded(manifest), 'release.flag': encoded(flag)}
        if existing is not None:
            if (existing.get('draft') or existing.get('target_commitish') != sha or
                    {item.get('name') for item in existing.get('assets', [])} != set(assets)):
                raise SystemExit('A Release for this commit exists but is incomplete; inspect it in Forgejo')
            print('Release already published:', sha)
            raise SystemExit(0)
        release = request('POST', api, encoded({'tag_name': 'sha-' + sha, 'name': repo + ' ' + sha[:8],
                          'target_commitish': sha, 'draft': True, 'prerelease': False}),
                          'application/json')
        release_url = api + '/' + str(release['id'])
        for name, data in assets.items():
            request('POST', release_url + '/assets?' + urllib.parse.urlencode({'name': name}),
                    data, 'application/octet-stream')
        request('PATCH', release_url, encoded({'draft': False}), 'application/json')
        print('Release ready:', sha)
        PY

  - name: ready-to-add
    image: bash
    commands:
      - |
        python3 - <<'PY'
        import errno
        import json
        import os
        import pathlib
        import urllib.error
        import urllib.parse
        import urllib.request

        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, req, fp, code, msg, headers, newurl):
                raise RuntimeError('Unexpected redirect from local Xenia status')

        manifest = json.loads(pathlib.Path('.release/cartridge.json').read_text())
        repo = os.environ.get('CI_REPO') or manifest['source']['release_repo']
        url = 'http://127.0.0.1:3014/api/v1/xenia/status/' + urllib.parse.quote(manifest['id'], safe='')
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
        try:
            with opener.open(url, timeout=5) as response:
                status = json.load(response)
        except urllib.error.HTTPError as error:
            status = json.load(error)
        except (urllib.error.URLError, TimeoutError) as error:
            reason = error.reason if isinstance(error, urllib.error.URLError) else error
            if isinstance(reason, TimeoutError) or getattr(reason, 'errno', None) == errno.ECONNREFUSED:
                print(f'Your tab release is ready. On your HomeServer, enter Admin Mode, press +, and choose "Add a tab". Under "Install a custom tab", paste https://git.home.arpa/{repo} into "Git repository link", then select "Install tab".')
                raise SystemExit(0)
            raise
        if 'entry' in status:
            print('Tab already added; the next update installs this Release')
            raise SystemExit(0)
        if status.get('runtime', {}).get('state') != 'entry-absent':
            raise SystemExit('Status did not identify an absent tab')
        print(f'Your tab is ready to add. On your HomeServer, enter Admin Mode, press +, and choose "Add a tab". Under "Install a custom tab", paste https://git.home.arpa/{repo} into "Git repository link", then select "Install tab".')
        PY
```

Each push to `main` builds with its full commit SHA and makes a Release tagged `sha-<sha>`. Its target commit is the same SHA. It carries `cartridge-<id>-x86_64`, that file's `.sha256` sidecar, a stamped `cartridge.json`, and `release.flag`; the digest in all three evidence files is the binary's SHA-256. The Release stays a draft until all assets upload. If a run fails after creating a draft, inspect it in Forgejo before retrying; do not silently replace a Release for the same SHA.

### Optional: build on a paired HomeSI

If you paired a HomeSI as a build helper (see **Build helper (Woodpecker)** in the HomeSI manual), uncomment the two lines in `.woodpecker.yml` shown below. Woodpecker will send this workflow to your HomeSI instead of the HomeServer:

```yaml
labels:
  household: homesi
```

In shorthand YAML, that is `labels: { household: homesi }`. Leave it out to build on the HomeServer.

## Add your tab

When your first Release is ready, the pipeline's last step says so. On your HomeServer, turn on **Admin Mode**, press **`+`**, and choose **Add a tab**. Under **Install a custom tab**, paste your tab's repository address (for example https://git.home.arpa/you/cartridge-weather) into **Git repository link** and press **Install tab**. Your HomeServer checks it first and tells you plainly if anything needs fixing. You add each new tab once; after that every push to main makes a new Release and the next update installs it. A failed run or update needs attention rather than being assumed successful.

## See also

- [Thyrsus: commit with your assistant](thyrsus.md)
- [Add or Remove a Portal](../admin/portals.md)
