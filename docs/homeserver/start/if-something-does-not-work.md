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
