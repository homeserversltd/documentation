![Owner Manual — Offline-first guides for every Sovereign 3 appliance](assets/hero.png)

# HOMESERVER Owner Manual

**The manual lives on the machine.** This repository is the MkDocs source for the owner manual served locally on every **Sovereign 3** appliance — HomeServer, HomeSI, and HomeTV — so you always have searchable, up-to-date answers on your own house network, even when the internet is down.

## Why a local manual

Cloud support portals go stale, move behind logins, or vanish right when your router is offline and you actually need help.

Every Sovereign 3 appliance serves its own profile-filtered manual right from the box: **HomeServer** serves `mkdocs.homeserver.yml`, **HomeSI** serves `mkdocs.homesi.yml`, and **HomeTV** serves `mkdocs.hometv.yml`. You see only the pages that apply to the machine you own, updated alongside the appliance itself.

## What the manual covers

![What the owner manual covers: Start here, Use your box, How it works, Look up](assets/how-it-works.png)

1. **Start here** — Plugging in, first-run walkthroughs, and setting up storage.
2. **Use your box** — Portal setup and service guides (Jellyfin, Navidrome, Piwigo, Vaultwarden, File Browser, Calibre-Web, Tailscale, Forgejo, Yarr, and HomeSI portals).
3. **How it works** — Plain-English guides to updates, your PIN, your own keys, backups, and Sway screen control.
4. **Look up** — Glossary of terms and troubleshooting steps when something does not work.

## Build locally

```bash
# Preview the full combined manual
mkdocs serve

# Or build a single appliance profile
mkdocs build -f mkdocs.homeserver.yml
mkdocs build -f mkdocs.homesi.yml
mkdocs build -f mkdocs.hometv.yml
```

## Part of the Sovereign 3

This manual documents the **Sovereign 3** appliance suite from **HOMESERVER LLC**:

- **[Coronatio](https://github.com/HOMESERVERSLTD/coronatio)** — The Rust front-door portal for your house
- **[Harmonia](https://github.com/HOMESERVERSLTD/harmonia)** — Self-healing updates for appliances you own
- **[Caduceus](https://github.com/HOMESERVERSLTD/caduceus)** — One verified control plane across web, CLI, and desktop
- **[Keyman](https://github.com/HOMESERVERSLTD/keyman)** — Local-only credential vault with zero cloud accounts
- **[Noesis](https://github.com/HOMESERVERSLTD/noesis)** — Private AI workbench running on your own hardware
- **[Rebis](https://github.com/HOMESERVERSLTD/rebis)** — Fail-closed network posture for appliances on the road
- **[sbin](https://github.com/HOMESERVERSLTD/sbin)** — System administration toolkit behind your appliance
- **[Linker](https://github.com/HOMESERVERSLTD/linker)** — Terminal hardlink manager for your NAS library
- **[xenia-kit](https://github.com/HOMESERVERSLTD/xenia-kit)** — Build custom tabs for your HomeServer in Rust

Learn more at **[arpaservers.com](https://arpaservers.com)**.

## License

Licensed under the **Business Source License 1.1**, automatically converting to **GNU Affero General Public License v3.0 (AGPL v3.0)** three years after each version's release. See [license](license). For commercial licensing or upfitter inquiries, contact `owner@arpaservers.com`.
