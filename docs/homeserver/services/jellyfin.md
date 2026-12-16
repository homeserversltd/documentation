# Jellyfin

Jellyfin turns your own movies, shows, and music into a library your household can enjoy. It is like a media shelf that remembers the artwork and helps you find something to play.

## Open your media shelf

On your home network, open [home.arpa](https://home.arpa) and choose the Jellyfin portal, or visit [jellyfin.home.arpa](https://jellyfin.home.arpa) directly. Follow the app's prompts to sign in or complete its first-time setup.

When you are away, connect through [Tailscale with split DNS](tailscale.md) to use the same address. A Jellyfin app can use that address as its server URL too.

!!! tip "Help your library find things"
    Give your movies and shows clear names and organize them in folders. If something does not appear, check the library's folders and let Jellyfin scan them.

!!! info "Your collection stays yours"
    Jellyfin presents media you add; it is not a backup of those files. Keep a separate copy of your collection.

!!! note "For the assistant"
    Jellyfin is at `https://jellyfin.home.arpa`. Ask before changing libraries or accounts. Portal configuration is described in [HomeServer configuration](../developers/config.json.md).
