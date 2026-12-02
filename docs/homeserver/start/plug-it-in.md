# Plug it in

Time to give your HomeServer a spot on your shelf and connect it to your home. Once it sits between your modem and the rest of your gear, every device in your house gets fast, private local networking automatically.

## What is in the box

Before you reach for cables, check that you have everything handy:

- Your HomeServer
- Power adapter (made specifically for your box)
- Ethernet cable
- Printed setup guide
- Setup card with your first password and PIN
- Prepared storage drive (if you ordered one with your box)

!!! tip "Pick a happy home for your box"
    Give your HomeServer a dry, shaded spot where air can move freely around it, away from heaters or direct sunlight. Always use the power adapter that came in the box, and unplug it during a big thunderstorm or if you are away for a long trip.

## How the cables connect

Your HomeServer sits right between your internet modem and everything else in your house:

```text
  internet ──► modem ──► [ WAN ] HomeServer [ LAN ] ──► your home gear:
                                                         • a Wi-Fi access point
                                                         • a network switch
                                                         • or your old router in bridge mode
```

!!! info "What's happening under the hood"
    The **WAN** port is the front door facing the outside internet (your modem). The **LAN** port is the hallway facing the inside of your home (your Wi-Fi and wired devices). Putting your HomeServer right here lets it hand out local addresses and serve `https://home.arpa` cleanly to every phone, tablet, and computer in your house.

## Connect it step by step

### 1. Prepare your Wi-Fi gear

Choose the setup that matches what you have at home:

=== "Using your old router for Wi-Fi"

    Put your old router into **bridge mode** first so it acts purely as a Wi-Fi transmitter while your HomeServer runs the network:

    1. Open your old router's settings page in a browser. The address is printed on a sticker on the router — many use `http://192.168.1.1`.
    2. Double-check that your Wi-Fi name and password are set the way you want them. Once bridge mode is on, you usually cannot reach the old router's settings page again without resetting it.
    3. Switch on **bridge mode** and save your changes.

=== "Using a switch or dedicated access point"

    No extra setup needed! Switches and standalone access points pass traffic right through, so you can jump straight to step 2.

### 2. Wire up the HomeServer

1. **Connect to the internet (WAN).** Plug one end of an Ethernet cable into the port marked **WAN** on your HomeServer, and plug the other end into your modem.
2. **Connect to your home network (LAN).** Plug a second Ethernet cable into the port marked **LAN** on your HomeServer, and plug the other end into the WAN/internet port of your bridged router, or into any port on your switch or access point.
3. **Plug in your storage drive.** Connect your USB storage drive to any USB port on the HomeServer. Your main services (movies, music, photos, files) live on this drive.

### 3. Power it on

1. Plug the power adapter into your HomeServer and into a wall outlet, then press the power button.
2. **Give your modem a quick fresh start:** unplug your modem for a few seconds and plug it back in. That tells the modem to introduce itself to your new HomeServer.
3. **Give it a couple of minutes to wake up.** You will see the lights come on as your HomeServer finishes starting its services.

!!! example "Ready for the fun part?"
    Once the lights settle, grab a phone or laptop on your home Wi-Fi and head to the next page: **[Open your HomeServer](open-your-homeserver.md)**.
