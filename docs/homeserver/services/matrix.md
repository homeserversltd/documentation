# Agora (Matrix)

Agora is your household's chat room on your own HomeServer. Use it to send a quick note to one person or make a room for everyone to drop into.

- [Agora](https://agora.home.arpa) is where you chat in your browser on desktop or mobile. It runs **Cinny**, a mobile-friendly Matrix web app you can add to your phone's home screen (**Add to Home screen** in Chrome or Safari).
- `https://matrix.home.arpa` is the address of your household's Matrix homeserver. Use it when a Matrix app asks for the homeserver URL.

Both addresses work only on your home network or through your home's [Tailscale connection](tailscale.md). Federation is off: your HomeServer does not connect its chat rooms or accounts to other Matrix servers.

## Create a household account

1. Open [Agora](https://agora.home.arpa) and choose **Create Account**. Anyone on your home network or authorized Tailscale connection can sign up without asking the HomeServer admin to create an account.
2. Keep `https://matrix.home.arpa` as the homeserver if asked. Pick a username and password and follow the prompts.
3. Sign in with your new account. Your Matrix ID looks like `@alex:home.arpa`; another person in your household can use it to start a chat with you.

## Make a bot account for Hermes on HomeSI

Give Hermes a separate account so his chats don't use your personal account. A separate browser profile lets you keep your own chat open while setting his up.

1. Use **Create Account** in Agora again, this time to make an account just for Hermes (for example, `hermes`).
2. On your HomeSI web screen (`https://si.home.arpa`, or `http://<your-homesi-address>` without a HomeServer), select **Enter Admin Mode** and open **Admin → System → Connections → Matrix** to open **Chat with your assistant**.
3. Keep **Matrix server address** at `https://matrix.home.arpa`, and enter the bot's **Bot username** and **Bot password**. HomeSI signs in once as its own device and stores the session in your vault, so signing out of Agora in a browser never disconnects Hermes.
4. Leave **Access token (advanced / optional)** blank unless you specifically prefer pasting a raw token from **Settings → About** (or **Settings → Account**).
5. Choose **Who can message your assistant** (or check **Let everyone with an account on your Matrix server message the assistant**), then select **Connect**. Once connected, try sending Hermes a direct message from your own allowed account.

!!! tip "Keep the bot's sign-in private"
    Enter the bot's password (or optional access token) only in **Chat with your assistant** on your HomeSI — never paste it into a chat message.

## Chat with Hermes

Once connected, household members can send Hermes a direct message from their own allowed accounts, or invite him to a room and `@mention` him there. On a phone, trust your HomeServer House CA, then open Agora in Chrome or Safari and choose **Add to Home screen**. Android Play Store apps such as Element X do not trust the user-installed House CA for your local server.

For the full setup, chat, and troubleshooting guide, open **Connect Hermes to Matrix** in your HomeSI manual at `/manual/homesi/matrix/` on your HomeSI.

!!! note "For the assistant"
    Synapse runs locally behind nginx at `https://matrix.home.arpa`. Cinny (Agora) is served at `https://agora.home.arpa`. Never expose or ask for access tokens or passwords in chat.
