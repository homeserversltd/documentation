# Transmission

Transmission helps you download and share files using BitTorrent. Its web page lets you add a download and see its progress from a device on your home network.

## Open Transmission

On your home network, visit [transmission.home.arpa](https://transmission.home.arpa) to open the web interface. Your HomeServer controls and status are at [home.arpa](https://home.arpa). When Transmission asks you to sign in, use the initial username `transmission`. Your initial password is your HomeServer's factory access key, printed on the sticker on your device. If you changed the password, use the one you chose instead.

Away from home, connect through [Tailscale with split DNS](tailscale.md) and use the same address. The Tailscale connection to your home is separate from the VPN used for Transmission's download traffic.

!!! tip "Check the connection first"
    Your HomeServer pairs Transmission with its VPN connection. Check the VPN and Transmission status in your HomeServer controls before starting a download.

!!! info "Make room and keep a copy"
    Downloads use space on your storage. Keep a separate backup of files you want to preserve, and download only material you have permission to use.

!!! note "For the assistant"
    Transmission's web address is `https://transmission.home.arpa` on the home network or a properly routed Tailscale connection; the initial username is `transmission`. Ask before starting, stopping, or deleting downloads; verify VPN status rather than assuming it. Never request or disclose credentials in chat.
