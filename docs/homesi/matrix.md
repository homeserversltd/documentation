# Connect Hermes to Matrix

Give Hermes a chat account of his own, and you can ask him for a hand from the same app you use to talk with your household.

```text
Agora bot account --> Matrix Connection on HomeSI --> Chat with Hermes
```

## Give Hermes a chat account

1. Open [Agora](https://agora.home.arpa) on your HomeServer. Select **Create Account** and make a separate account for Hermes. If your household uses a different Matrix homeserver, create the account there instead.
2. While signed in to that account in Element Web, select your profile icon. Go to **All settings → Help & About → Access Token** and copy the token.

!!! info "The token is the key to the bot account"
    The token lets Hermes use the bot account without knowing its password. Paste it only into the **Matrix Connection** dialog on your HomeSI, not into a message. Keep the bot's Element session signed in; signing out can invalidate its token.

## Connect from your HomeSI

1. Open your HomeSI web screen and select **Enter Admin Mode**. If the screen asks for your PIN, enter it there.
2. Open **Admin → System → Matrix**. This opens the **Matrix Connection** dialog.
3. Check **Homeserver**. For Agora, keep `https://matrix.home.arpa`. If you made the bot account on another server, enter that server's homeserver URL.
4. Paste the bot's token into **Access token (optional)**. Leave it blank only if the right token is already saved in your box's Keyman vault. The field never shows the saved token.
5. In **Allowed users**, enter the Matrix IDs of the people who can talk to Hermes, separated by commas. For example: `@alex:home.arpa, @sam:home.arpa`. If everyone on your household Matrix server should be able to talk to Hermes, check **Allow all household Matrix users** instead.
6. Select **Connect**.

## Say hello

Wait a moment while your HomeSI checks the token and restarts Hermes's messaging gateway. Look at the top of the dialog for **Connected** and your bot's Matrix ID, such as `@hermes:home.arpa`.

From your own allowed account in Agora, start a direct message with that ID. If you use another Matrix homeserver, do this in your usual Matrix app. Send a quick hello and look for a reply. You can also invite Hermes to a household room and `@mention` him there.

!!! tip "Still seeing Not connected?"
    Give the gateway a moment to finish starting. Close and reopen **Matrix** to check the latest status before trying **Connect** again.

!!! note "For the assistant"
    Never ask the owner to paste a Matrix access token or PIN into chat. Have the owner enter secrets on their HomeSI screen.

    - `POST /api/v1/hermes/matrix/read-hermes-matrix-connection` reads connection status without returning secrets.
    - `POST /api/v1/hermes/matrix/connect-hermes-to-matrix-homeserver` changes the connection. Use it only at the owner's request; it requires the owner to confirm with their PIN if PIN protection is enabled.

## See also

- [Ask Hermes for a hand](ask-hermes.md)
- [Secrets and your vault](secrets-and-vault.md)
