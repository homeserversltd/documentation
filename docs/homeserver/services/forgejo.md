# Forgejo

Forgejo gives your household a home for Git projects on your own HomeServer. Think of a repository as a workshop notebook: it keeps your files and their history together, so you can return to an earlier version or work with someone you trust.

## Open your workshop

1. On your home network, open [git.home.arpa](https://git.home.arpa).
2. Sign in with username `owner`. Your initial password is your HomeServer's factory access key, printed on the sticker on your device. If you changed your Forgejo password, use the one you chose instead.
3. Create a repository and choose private visibility when you want to keep a project to yourself or invited collaborators.

At first boot, your HomeServer creates its own local Forgejo access token and stores it in your box's encrypted vault. Learn more about [your vault and keys](../../how/keys.md) and [using Forgejo with Thyrsus](../../services/thyrsus.md).

!!! tip "Private does not mean backed up"
    A repository on your HomeServer still needs a separate copy. See [how your backups work](../../how/backups.md) for the bigger picture.

## Vibe coding with HomeSI

In [Forgejo](https://git.home.arpa), open **Settings → Applications** and create one access token for HomeSI. Expand **Select permissions** and set both **`repository`** and **`user`** to **Read and Write**. Copy the token as soon as you generate it. This is separate from the token your HomeServer makes for itself. On HomeSI, enter Admin Mode and save it under **Admin → System → Secrets & Access → Your Keys → Your HomeServer's Forgejo token**, not in chat.

Ask Hermes in [Agora](https://agora.home.arpa) for a tab. Hermes creates the repository in Forgejo, and HomeServer sets up [Woodpecker](https://ci.home.arpa) to build it automatically. Once the release is ready, go to [home.arpa](https://home.arpa) and choose **Admin Mode → `+` → Add a tab → Install a custom tab**. If Hermes says build setup didn't finish, see [Turn on automation](../../services/your-own-tab.md#turn-on-automation).

!!! example "Try it"
    Start a small private repository for a household project. Add a note, make a change, and explore its history to see how Git remembers each version.

!!! note "For the assistant"
    Forgejo is at `https://git.home.arpa`; the initial username is `owner`. Ask before creating or changing a repository; never request or disclose credentials or access tokens in chat.
