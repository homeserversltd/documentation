# Connect Hermes to Matrix

Give Hermes a chat account of his own, and you can ask him for a hand from the same app you use to talk with your household. Whether you're at your desk or on your phone, your conversation is just a message away.

```text
Agora bot account --> Matrix Connection on HomeSI --> Chat with Hermes
```

## Set up the connection

### Give Hermes a chat account

1. Open [Agora](https://agora.home.arpa) on your HomeServer. Select **Create Account** and make a separate account for Hermes. If you use another Matrix homeserver, create the account there instead.
2. While signed in to that account in Agora (Cinny), open **Settings → About** (or **Settings → Account**) and copy the **Access Token**.

!!! info "Keep the bot account's token private"
    The token lets Hermes use the bot account without knowing its password. Paste it only into the **Matrix Connection** dialog on your HomeSI, not into a message. Keep the bot's browser session signed in; signing out can invalidate its token.

### Connect from your HomeSI

1. Open your HomeSI web screen and select **Enter Admin Mode**. If the screen asks for your PIN, enter it there.
2. Open **Admin → System → Matrix** to open the **Matrix Connection** dialog.
3. Check **Homeserver**. For Agora, keep `https://matrix.home.arpa`. For another server, enter its homeserver URL.
4. Paste the bot's token into **Access token (optional)**. Leave it blank only if the right token is already saved in your box's vault. The field never shows the saved token.
5. In **Allowed users**, enter the Matrix IDs of the people who can talk to Hermes, separated by commas. For example: `@alex:home.arpa, @sam:home.arpa`. To allow everyone on your household Matrix server instead, check **Allow all household Matrix users**.
6. Select **Connect**.

Wait a moment while HomeSI checks the connection and restarts Hermes's messaging gateway. Look for **Connected** and the bot's Matrix ID at the top of the dialog.

!!! example "Say hello"
    Sign in with your own allowed account in Agora or your usual Matrix app. Start a direct message to the bot's Matrix ID, send a hello, and look for Hermes's reply.

## How chatting with Hermes works

| Where you chat | What to do | What to expect |
| --- | --- | --- |
| Direct message | Send Hermes a message from your own allowed account. | Hermes replies without an `@mention`. Each direct message has its own private session. |
| Household room | Invite Hermes to the room, then `@mention` him in a message. | Hermes joins automatically. By default, he answers when mentioned, starts a thread for his reply, and keeps session history separate for each person in the shared room. |
| Thread with Hermes | Reply in a thread where Hermes has already answered. | You can continue the conversation there without another `@mention`. |

Session separation helps Hermes keep conversations in context. It does not hide messages in a shared room from its members; use a direct message when you want a private chat.

You can send text, images, files, audio, and native voice messages. To see available commands, send `/commands`. If your Matrix app reserves `/` for its own commands, send `!commands` instead. Hermes also uses emoji reactions to show that he is processing a message.

## Use Matrix on phones, desktops, and other apps

### Phones

On iPhone or Android, first install and trust your HomeServer House CA certificate on the phone. Then open [Agora](https://agora.home.arpa) in Safari or Chrome and choose **Add to Home screen**. Agora runs as a handy web app, so you can return to your chats from your home screen.

!!! tip "Why use Agora on Android?"
    Android Matrix apps from the Play Store, such as Element X, ignore user-installed CA certificates. They cannot trust a local-only `home.arpa` server using your House CA. Agora in your browser is the friendly route into your household chat.

### Desktop and other homeservers

Open [Agora](https://agora.home.arpa) in a desktop browser. If your bot account is on another Matrix homeserver, such as Synapse, Conduit, or matrix.org, use a compatible Matrix client and point it to that homeserver's URL. Your account and Hermes's bot need to be able to share the same chat there.

### Away from home

Turn on your household Tailscale connection on your device to reach Agora and your HomeServer while you're away. Your HomeServer's Matrix federation stays off: Tailscale gives you a private route home, not a connection between your household server and other Matrix servers.

## Who can talk to Hermes

**Allowed users** limits access to the Matrix IDs you list in the connection dialog. **Allow all household Matrix users** lets everyone on your household Matrix server talk to Hermes instead. Choose the option that suits your household.

Keep each person's Matrix account separate from Hermes's bot account. Hermes ignores messages from his own Matrix ID, so a person signed in as the bot cannot chat with him that way.

Want separate assistants, rooms, and memories for different members of your household? See [Separate Hermes profiles](profiles.md).

## Troubleshooting

| What you see | What to try |
| --- | --- |
| Hermes ignores your message | Check that your Matrix ID is in **Allowed users**, or that **Allow all household Matrix users** is selected. In a household room, `@mention` Hermes unless you are continuing a thread where he already replied. |
| The token stopped working | Signing out of the bot's browser session can invalidate its token. Sign in to the bot account again, copy its current token, and enter it in **Matrix Connection** on HomeSI. |
| The dialog says **Not connected** | Give the messaging gateway a moment to restart. Close and reopen **Matrix** to check the latest status before trying **Connect** again. |
| Agora is unreachable away from home | Turn on your household Tailscale connection on your device, then try again. |

!!! note "For the assistant"
    Never ask the owner to paste a Matrix access token or PIN into chat. Have the owner enter secrets on their HomeSI screen.

    - `POST /api/v1/hermes/matrix/read-hermes-matrix-connection` reads connection status without returning secrets.
    - `POST /api/v1/hermes/matrix/connect-hermes-to-matrix-homeserver` changes the connection. Use it only at the owner's request; it requires the owner to confirm with their PIN if PIN protection is enabled.

## See also

- [Ask Hermes for a hand](ask-hermes.md)
- [Separate Hermes profiles](profiles.md)
- [Secrets and your vault](secrets-and-vault.md)
