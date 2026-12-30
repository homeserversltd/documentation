# If something does not work

Hit a snag? Take a breath — almost every hiccup during home network setup comes down to a loose cable, a modem that hasn't met the HomeServer yet, or a browser trying the wrong address. Walk through whichever section fits what you are seeing.

## No internet

1. **Check the clicks.** Give each Ethernet cable a gentle push until you feel it click into place.
2. **Check WAN vs. LAN.** Make sure the cable from your modem is in the **WAN** port and the cable to your Wi-Fi or switch is in the **LAN** port. See the cable map in [Plug it in](plug-it-in.md).
3. **Fresh handshake.** Restart your modem first, wait a minute for its lights to settle, then restart your HomeServer.
4. **Rule out the street.** If the modem itself shows no internet light, check with your internet provider to see if there is an outage in your neighborhood.

## A device cannot join Wi-Fi

1. Double-check that Wi-Fi is switched on for that phone, tablet, or laptop.
2. Re-enter the Wi-Fi name and password carefully (watch out for uppercase letters and extra spaces).
3. Restart your Wi-Fi access point or bridged router and give it a minute to broadcast again.

## `https://home.arpa` does not open

1. **Check your connection.** Make sure your device is on your HomeServer's home network, then double-check that you typed `https://home.arpa` in the browser's address bar.
2. **Give a freshly booted box a moment.** If you just powered on your HomeServer, wait two or three minutes while it finishes starting its services.
3. **Restart the chain.** Restart your access point or switch so every device reconnects cleanly through your HomeServer.
4. **Check bridge mode.** If devices still cannot connect, verify that your old router is in bridge mode and passing traffic through to your HomeServer.

## You forgot the first password

Your first password is printed on the sticker right on your HomeServer. Because your box is privately yours, the company never keeps a copy of your password.

## You forgot your Admin PIN

If you have not changed your Admin PIN yet, the factory default PIN is `1`.

If you changed your Admin PIN and forgot it, physical ownership always wins — you can never lock yourself out of a machine in your own home:

1. Plug a keyboard and monitor directly into your HomeServer to open a local terminal screen (TTY).
2. Sign in using the **root password** printed on the sticker on your unit (or sign in as `owner` and use `sudo`).
3. Inspect or update `global.admin.pin` inside `/etc/appliance/config.json`, save the file, and sign back into `https://home.arpa` with your new PIN.

## Still stuck?

If you can open your dashboard, [Activity and recording detail](../../how/activity.md) shows you how to look up what happened and copy details for support.

Email [support@arpaservers.com](mailto:support@arpaservers.com) and let us know which appliance you have and what you are seeing — we are happy to help walk you through it.
