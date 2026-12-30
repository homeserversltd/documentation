# Welcome to your HomeServer

Your HomeServer is the heart of your home network — a quiet little machine that lives in your house, gives every phone and laptop its local address, keeps your files safe under your own roof, and runs your movies, music, photos, passwords, and books with nobody renting them back to you.

```text
  internet ──► modem ──► [ Your HomeServer ] ──► Wi-Fi & devices
                                │
                                ├──► your movies, music, photos & books
                                ├──► your passwords & private files
                                └──► https://home.arpa (your home dashboard)
```

!!! tip "This manual lives right on your box"
    Everything you are reading right now is served directly from your HomeServer at `https://docs.home.arpa`, so it works even if your internet is out. On a HomeSI or HomeTV, open `http://localhost:8005` right on the box (or `/manual/` on your HomeSI web screen).

## Start here

Setting up for the first time? Walk through these five quick stops in order and you will be up and running:

1. [Plug it in](start/plug-it-in.md) — connect the cables and bring your HomeServer to life
2. [Open your HomeServer](start/open-your-homeserver.md) — visit `https://home.arpa` and unlock your vault
3. [Set up your storage](start/set-up-storage.md) — connect your drive so your services have a home
4. [Set your PIN](../how/pin.md) — lock in your personal PIN for box changes
5. [Turn on updates](../how/updates.md) — choose when and how your box stays fresh

## Use your box

### Everyday services

Everything below runs privately inside your house:

- [Jellyfin](services/jellyfin.md) — your personal cinema for movies and TV shows
- [Navidrome](services/navidrome.md) — your music library, ready to stream anywhere at home
- [Piwigo](services/piwigo.md) — your family photo albums, organized the way you like
- [Recipya](services/recipya.md) — keep your household recipes together
- [Vaultwarden](services/vaultwarden.md) — your private password vault, synced across your devices
- [File Browser](services/filebrowser.md) — browse, upload, and share files right from a web browser
- [Calibre Web](services/calibreweb.md) — your personal ebook shelf
- [Tailscale](services/tailscale.md) — reach your HomeServer securely when you are away from home
- [Agora (Matrix)](services/matrix.md) — chat with your household
- [Transmission](services/transmission.md) — manage downloads straight onto your storage
- [Yarr](services/yarr.md) — follow your favorite blogs and news feeds in one calm place
- [Forgejo](services/forgejo.md) — keep your Git projects close to home
- [SearXNG](services/searxng.md) — search the web from your household's own search page
- [Adblock](services/adblock.md) — filter unwanted domains for devices on your network
- [Linker](services/linker.md) — organize your NAS library without making extra copies
- [Samba (Network Shares)](services/samba.md) — open shared files in your computer's file manager

### Making your screen your own

#### Day-1 vibe coding on HomeServer

With HomeSI doing the building, your HomeServer is the workshop, chat room, and stage. Chat with Hermes in [Agora](https://agora.home.arpa), and [make a Forgejo access token](services/forgejo.md#vibe-coding-with-homesi) once for HomeSI. [Forgejo](https://git.home.arpa) keeps the code at home, and [Woodpecker](https://ci.home.arpa) builds the release automatically. Once it's ready, open [your dashboard](https://home.arpa) and choose **Admin Mode → `+` → Add a tab → Install a custom tab**.

- [Add or Remove a Portal](../admin/portals.md) — pin new tiles to your home dashboard
- [Your own tab](../services/your-own-tab.md) — bring a new app tab right into your HomeServer
- [Thyrsus: commit with your assistant](../services/thyrsus.md) — review and approve changes with your assistant

Your storage and backups have a guide too, just below.

## How it works

Curious what makes your box tick? These short reads pull back the curtain:

- [One door for every button](../how/one-door.md) — why every screen, button, and assistant speaks the same language
- [Updates](../how/updates.md) — how your box stays current without surprising you
- [Three parts update together](../how/pinned-set.md) — how your box guarantees it never gets stuck half-updated
- [Your PIN](../how/pin.md) — how one quick PIN keeps big changes safe
- [Your own keys](../how/keys.md) — how your box keeps its secrets
- [How your backups work](../how/backups.md) — how copies of your files find their way to safety
- [Activity and recording detail](../how/activity.md) — see what changed and gather details for support
- [Locking everyone else out](certificates/security-best-practices.md) — keep control of your box
- [Trust your HomeServer certificate](certificates/index.md) — help your devices recognize your HomeServer

## Look up

- [Words used in this manual](../glossary.md) — plain-English meanings for the names you will see
- [If something does not work](start/if-something-does-not-work.md) — calm, step-by-step checks when something feels off
