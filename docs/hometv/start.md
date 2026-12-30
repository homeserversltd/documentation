# Set up your HomeTV

Let's get your HomeTV connected to your television and home network so you can kick back and enjoy it.

## Getting connected

```text
  TV ◄── HDMI ── HomeTV ── Ethernet ──► home network
                     │
                   power
```

1. Connect an HDMI cable from your HomeTV to your television, and remember which input you used.
2. Connect an Ethernet cable from HomeTV to your home network. (No wall Ethernet jack behind the TV? You can plug into a nearby mesh node's Ethernet port, connect over Wi-Fi in **Settings**, or use a powerline/MoCA adapter — see [Travel and network](travel-network.md).)
3. Connect the power adapter to HomeTV and a power outlet.
4. Turn on your television and select the matching HDMI input.
5. Press the HomeTV power button and give it a moment to start. The desktop and its top bar will appear on your TV.

## Make it yours

1. Open **Settings** from the app launcher on the top bar.
2. Every HomeTV ships with the factory default Admin PIN **`1`** — separate from the unique **Appliance Skeleton Key** printed on the physical sticker on your box. When asked for the Admin PIN, enter **`1`**, then change it to a personal PIN you choose; [Your PIN](../how/pin.md) explains how the PIN and sticker password stay separate.
3. In Settings, open **Updates** and turn on **Automatic updates**. See [Updates](../how/updates.md) for what happens next.
4. Explore [Settings](settings.md) and [Your screen and top bar](screen-and-bar.md) when you are ready.

!!! tip "A blank screen?"
    Check that both ends of the HDMI cable are snug and that your television is showing the input you connected.

!!! tip "Keep the sticker on your box safe"
    Your box's unique **Appliance Skeleton Key** (root password) was generated specifically for your HomeTV and is printed on the sticker on the unit — separate from the factory default Admin PIN **`1`**. Keep your box — and its sticker — somewhere only people you trust can reach.

## Living-room screen for Sovereign Three (Moonlight & vibe coding)

Open **Moonlight** on HomeTV and select your HomeSI. Leave the four-digit pairing code on the TV. On your phone or laptop, open [HomeSI](https://si.home.arpa), enter Admin Mode, and use **Admin → System → Connections → Remote Desktop** to enter the code and select **Pair**. Then choose the HomeSI desktop in Moonlight to build with Hermes and preview your work from the couch. See [Stream your HomeSI with Moonlight](moonlight.md) if your HomeSI doesn't appear.

You can also use HomeTV's browser without streaming: open [Agora](https://agora.home.arpa) to chat with Hermes, or [home.arpa](https://home.arpa) to use your finished HomeServer tabs on the TV.
