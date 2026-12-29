# Plug it in

Time to give your HomeServer a spot on your shelf and connect it to your home. Once it sits between your modem and the rest of your gear, every device in your house gets fast, private local networking automatically.

## What is in the box

Before you reach for cables, check that you have everything handy:

- Your HomeServer (with its password sticker on the unit)
- Power adapter (made specifically for your box)
- Ethernet cable
- Printed setup guide
- Prepared storage drive (if you ordered one with your box)

!!! tip "Pick a happy home for your box"
    Give your HomeServer a dry, shaded spot where air can move freely around it, away from heaters or direct sunlight. Always use the power adapter that came in the box, and unplug it during a big thunderstorm or if you are away for a long trip.

## How the cables connect

Your HomeServer sits right between your internet modem and everything else in your house. Pick the diagram below that matches the gear you already have:

### Layout 1: ISP combo modem/router + Mesh Wi-Fi in Access Point mode

Many internet providers give you a single combo box that acts as both modem and Wi-Fi router. Turn off its built-in Wi-Fi (or set it to bridge/passthrough if your provider allows it), plug your HomeServer's **WAN** port into it, and run your **LAN** cable into your main mesh node set to **Access Point** mode.

```text
  internet ──► ISP combo box ──► [ WAN ] HomeServer [ LAN ] ──► Mesh main node (Access Point mode)
                 (Wi-Fi off)                                         ├──► wireless mesh nodes
                                                                     └──► your phones, laptops & TV
```

### Layout 2: Standalone modem + Wi-Fi router in Access Point mode

If you have a separate modem and your own Wi-Fi router, place the HomeServer right between them and switch your Wi-Fi router into **Access Point** (bridge) mode so it handles wireless while your HomeServer runs the home network.

```text
  internet ──► standalone modem ──► [ WAN ] HomeServer [ LAN ] ──► Wi-Fi router (Access Point mode)
                                                                        ├──► Wi-Fi devices
                                                                        └──► wired Ethernet ports
```

### Layout 3: Standalone modem + network switch / dedicated Access Point

Using a simple network switch and a dedicated **Access Point**? Switches and standalone **Access Point** units pass traffic straight through, so no mode change is needed at all.

```text
  internet ──► standalone modem ──► [ WAN ] HomeServer [ LAN ] ──► network switch
                                                                        ├──► dedicated Access Point (Wi-Fi)
                                                                        └──► HomeSI, HomeTV & wired gear
```

!!! info "What's happening under the hood"
    The **WAN** port is the front door facing the outside internet (your modem). The **LAN** port is the hallway facing the inside of your home (your Wi-Fi and wired devices). Putting your HomeServer right here lets it hand out local addresses and serve `https://home.arpa` cleanly to every phone, tablet, and computer in your house.

!!! tip "Connecting HomeTV with no wall Ethernet jack"
    You don't need to drill holes or run a long cable across the living room for your HomeTV. Here are four easy ways to reach your HomeServer network behind the TV:

    - **Plug into a nearby mesh node:** most mesh satellites have an Ethernet port on the back — plug your HomeTV straight into the node sitting beside your TV.
    - **Use HomeTV's built-in Wi-Fi:** connect HomeTV directly to your home Wi-Fi from **Settings** (see **Travel and network** in your HomeTV manual).
    - **Use a powerline or MoCA adapter:** send a wired link over existing electrical outlets or coax TV jacks.
    - **Use a Wi-Fi bridge:** a compact Ethernet-to-Wi-Fi bridge gives HomeTV a steady plugged-in link anywhere in the room.

## Connect it step by step

### 1. Prepare your Wi-Fi gear

Choose the setup that matches what you have at home:

=== "Mesh Wi-Fi or Wi-Fi router in Access Point mode"

    Put your mesh system or old Wi-Fi router into **Access Point** (bridge) mode so it acts purely as a Wi-Fi transmitter while your HomeServer runs the network:

    1. Open your mesh app or router settings page in a browser. The address is printed on a sticker on the router — many use `http://192.168.1.1`.
    2. Double-check that your Wi-Fi name and password are set the way you want them. Once **Access Point** / bridge mode is on, a standalone router's old settings page may move to a new address or require a reset to change again.
    3. Switch on **Access Point** mode (sometimes labeled **Bridge mode**) and save your changes. If you are using an ISP combo modem/router, turn off its built-in Wi-Fi so devices only join your mesh or router.

    ??? tip "Where to find Bridge / Access Point mode on common ISP gateways & mesh apps"
        | Gear | What it is called & where to find it |
        | --- | --- |
        | **Xfinity / Comcast** | Open `http://10.0.0.1` (or the Xfinity app) → **Gateway → At a Glance → Bridge Mode → Enable**. |
        | **AT&T Fiber** | Open `http://192.168.1.254` → **Firewall → IP Passthrough** (mode **DHCPS-fixed** to your HomeServer), then turn off the gateway's built-in Wi-Fi radios under **Home Network → Wi-Fi**. |
        | **Spectrum / Verizon FiOS** | If you have a separate standalone modem, plug straight into HomeServer's **WAN** port. If you have an ISP combo router, disable its Wi-Fi radios or enable Bridge Mode in its admin page. |
        | **Eero** | Eero app → **Settings → Network settings → DHCP & NAT → Bridge**. |
        | **Google Nest Wi-Fi** | Google Home app → **Wi-Fi → Settings → Advanced networking → Network mode → Bridge mode**. |
        | **Netgear Orbi / Nighthawk** | Router admin page or app → **Advanced → Advanced Setup → Router / AP Mode → AP Mode**. |
        | **TP-Link Deco** | Deco app → **More → Advanced → Operation Mode → Access Point**. |

    !!! note "What if your internet provider locks out bridge mode?"
        No problem. Leave your ISP box upstream, turn off its built-in Wi-Fi (so devices don't bypass your HomeServer), plug your HomeServer's **WAN** port into one of its Ethernet ports, and connect your home Wi-Fi or switch to your HomeServer's **LAN** port. Everyday home browsing, media, passwords, and private Tailscale remote access work cleanly behind an ISP router.

=== "Using a switch or dedicated Access Point"

    No extra setup needed! Switches and standalone **Access Point** units pass traffic right through, so you can jump straight to step 2.

### 2. Wire up the HomeServer

1. **Connect to the internet (WAN).** Plug one end of an Ethernet cable into the port marked **WAN** on your HomeServer, and plug the other end into your modem (or ISP combo box).
2. **Connect to your home network (LAN).** Plug a second Ethernet cable into the port marked **LAN** on your HomeServer, and plug the other end into the WAN/internet port of your **Access Point** mode mesh node or router, or into any port on your switch or dedicated **Access Point**.
3. **Plug in your storage drive.** Connect your USB storage drive to any USB port on the HomeServer. Your main services (movies, music, photos, files) live on this drive.

### 3. Power it on

1. Plug the power adapter into your HomeServer and into a wall outlet, then press the power button.
2. **Give your modem a quick fresh start:** unplug your modem for a few seconds and plug it back in. That tells the modem to introduce itself to your new HomeServer.
3. **Give it a couple of minutes to wake up.** You will see the lights come on as your HomeServer finishes starting its services.

!!! example "Ready for the fun part?"
    Once the lights settle, grab a phone or laptop on your home Wi-Fi and head to the next page: **[Open your HomeServer](open-your-homeserver.md)**.
