# Navidrome

Navidrome makes your own music collection easy to browse and play around the house. Put on an album, find an artist, or make a playlist for the next long drive.

## Open your music

On your home network, open [home.arpa](https://home.arpa) and choose the music portal, or go directly to [music.home.arpa](https://music.home.arpa).

Use `admin` as your username. Your initial password is your HomeServer's factory access key, printed on the sticker on your device. If you have changed your Navidrome password, use the one you chose instead.

Away from home, connect through [Tailscale with split DNS](tailscale.md) to use the same address. Compatible music apps can use it as their server address.

!!! tip "Make your collection easy to find"
    Clear artist, album, and track information helps Navidrome organize your music. If a new album is missing, check the library folder and allow time for a scan.

!!! example "Try it"
    Pick an album you love, play a track, and make a short playlist for someone in your household.

!!! note "For the assistant"
    Navidrome is at `https://music.home.arpa`; the initial username is `admin`. Ask before changing the library or accounts. Never request or disclose credentials in chat. Portal configuration is described in [HomeServer configuration](../developers/config.json.md).
