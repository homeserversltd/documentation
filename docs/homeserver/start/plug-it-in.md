# Plug it in

This page connects a new HomeServer to your modem and your home network.

## What is in the box

- HomeServer
- Power adapter
- Ethernet cable
- Printed setup guide
- Card with your first password and PIN
- Prepared storage drive, if you bought one

## Safety

- Keep the HomeServer dry.
- Keep it away from heat and direct sunlight.
- Use only the power adapter that came with it.
- Put it where air can move around it.
- Unplug it during a thunderstorm and when you will not use it for a long time.

## How the cables go

```text
 internet ──► modem ──► [WAN] HomeServer [LAN] ──► one of:
                                                    - an access point
                                                    - a switch
                                                    - your old router, in bridge mode
```

The HomeServer goes between your modem and all your other devices.

## Steps

1. **If you keep your old router**, put it in bridge mode first.
    1. Open the settings page of the router. The address is on the router. Many routers use `http://192.168.1.1`.
    2. Make sure the Wi-Fi name and password are the ones you want. After bridge mode you can lose this settings page until you reset the router.
    3. Turn on bridge mode. Save.
2. **If you use a switch or an access point**, go to step 3.
3. **Connect the HomeServer to the internet.**
    1. Put one end of the Ethernet cable in the port marked WAN on the HomeServer.
    2. Put the other end in your modem.
4. **Connect the HomeServer to your network.**
    1. Put one end of a second Ethernet cable in the port marked LAN on the HomeServer.
    2. Put the other end in the WAN or internet port of your bridged router, or in any port of your switch or access point.
5. **Connect the storage drive.** Put the drive in any USB port of the HomeServer. The HomeServer needs a storage drive for its main services.
6. **Turn it on.**
    1. Connect the power adapter to the HomeServer and to a wall outlet.
    2. Press the power button.
    3. Unplug your modem. Plug it in again. This makes the modem connect to the HomeServer.
7. **Wait.** Give the HomeServer a few minutes to start. The lights come on.

Next: [Open your HomeServer](open-your-homeserver.md)
