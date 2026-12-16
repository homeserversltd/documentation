# Tailscale

Tailscale gives your devices a private connection to your home network when you are away. Think of it as a familiar path home for your phone or laptop, even when you are not on your home Wi-Fi.

## Connect your devices

Open [home.arpa](https://home.arpa), enter **Admin Mode**, and use your HomeServer's Tailscale controls to connect it to your account. Install [Tailscale](https://tailscale.com/download) on each device you want to use away from home and connect it to the same tailnet.

## Use your home names everywhere (split DNS)

Set this up once, and the same addresses you use at home can work on your phone or laptop away from home. For example, household chat stays at `https://agora.home.arpa`.

Your HomeServer answers `home.arpa` names at `192.168.123.1`. Away from home, your devices need a route to that address and an instruction to ask it about `home.arpa` names. Set both in the [Tailscale admin console](https://login.tailscale.com/admin).

1. **Share your home network with your tailnet.** Open **Machines**, open the **⋯** menu on your HomeServer, and choose **Edit route settings**. Turn on **192.168.123.0/24** and save. If the route is not offered, check your HomeServer's Tailscale settings first.
2. **Send home names to your HomeServer.** Under **DNS → Nameservers**, choose **Add nameserver → Custom**. Enter `192.168.123.1`, turn on **Restrict to domain**, enter `home.arpa`, and save.
3. **Check your device.** Enable Tailscale DNS and, where your device requires it, accept the advertised route. Your device must also trust your HomeServer's certificate; see [Certificates](../certificates/index.md).
4. **Try it away from home.** Turn off Wi-Fi on your phone, connect Tailscale over mobile data, and open `https://agora.home.arpa`.

!!! tip "One address everywhere"
    With the route and split DNS working, use the same `home.arpa` addresses at home and away. Other domain names keep using your device's usual DNS settings.

!!! info "If a home address does not open"
    Check that both devices are connected to the correct tailnet, the route is enabled, and Tailscale DNS is on. Also check that your device trusts your HomeServer's certificate.

!!! note "For the assistant"
    Split DNS routes `home.arpa` queries to `192.168.123.1`; the advertised home route is `192.168.123.0/24`. Ask before changing network settings and verify both routing and DNS afterward. See [HomeServer configuration](../developers/config.json.md) for portal settings.
