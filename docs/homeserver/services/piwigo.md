# Piwigo

Piwigo gives your household a gallery for the photos you want to enjoy together. Arrange pictures into albums, add descriptions, and revisit favorite moments without relying on a public photo site.

## Open your gallery

On your home network, open [home.arpa](https://home.arpa) and choose the photos portal, or visit [photos.home.arpa](https://photos.home.arpa) directly.

Use `owner` as your username. Your initial password is your HomeServer's factory access key, printed on the sticker on your device. If you have changed your Piwigo password, use the one you chose instead.

Away from home, connect through [Tailscale with split DNS](tailscale.md) to use the same address.

!!! warning "Keep photos on your household storage"
    Use [File Browser](filebrowser.md) to put photos in your NAS photo folder rather than uploading directly through Piwigo. In Piwigo's administration tools, synchronize the files so the gallery can find them. Keep a separate backup of your originals.

!!! tip "A little organization goes a long way"
    Make albums for occasions or people and review their visibility before sharing them with others.

!!! note "For the assistant"
    Piwigo is at `https://photos.home.arpa`; the initial username is `owner`. Ask before uploading, deleting, or sharing photos. Never request or disclose credentials in chat. Portal configuration is described in [HomeServer configuration](../developers/config.json.md).
