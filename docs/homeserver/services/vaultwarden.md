# Vaultwarden

Vaultwarden gives your household a place on your HomeServer for a password vault. It works with compatible Bitwarden apps and browser extensions, so you can keep useful logins together instead of remembering each one.

## Open your vault

On your home network, open [home.arpa](https://home.arpa) and choose the vault portal, or visit [vault.home.arpa](https://vault.home.arpa). Each household member creates their own account directly in Vaultwarden and chooses their own master password.

The administrator panel at [vault.home.arpa/admin](https://vault.home.arpa/admin) uses your HomeServer's factory access key, printed on the sticker on your device. This is separate from your personal vault account.

When a compatible app asks for a self-hosted server address, use `https://vault.home.arpa`. Away from home, connect through [Tailscale with split DNS](tailscale.md) to reach that same address.

!!! tip "Keep your vault safe"
    Choose a strong master password you can remember, and do not share it in chat. Keep a separate backup of your vault and protect any export carefully.

!!! info "Check the address"
    If an app cannot connect, check its server address and your network connection. Your device also needs to trust your HomeServer's certificate.

!!! note "For the assistant"
    Vaultwarden is at `https://vault.home.arpa`; household members create their own accounts. The `/admin` panel uses the factory access key on the device sticker. Never ask for or disclose vault credentials or secret entries. Ask before changing accounts; see [HomeServer configuration](../developers/config.json.md) for portal settings.
