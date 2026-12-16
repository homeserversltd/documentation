# Adblock

Your HomeServer can filter known advertising and unwanted domains as devices ask for their addresses. Think of it as a neighborhood directory that declines to give directions to some unwanted destinations before a page loads.

Because this filtering happens at your network's DNS service, phones, computers, and other devices using your HomeServer for DNS can share the protection without each needing its own browser extension. A device using a different DNS service may bypass it, and no blocklist catches every advertisement.

## Manage it at home

Open [home.arpa](https://home.arpa), enter **Admin Mode**, and use the DNS controls to review the filtering options. If a favorite site stops working, check whether filtering is involved before changing your settings.

!!! tip "Keep the welcome mat useful"
    DNS filtering works on domain names, not on every piece of a page. Some ads share a domain with content you want, and some apps use their own DNS settings.

!!! note "For the assistant"
    DNS filtering applies to devices using the HomeServer's DNS. Ask before changing DNS settings, and verify the result.
