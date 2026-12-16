# File Browser

File Browser lets you visit your HomeServer's files in a web browser. Think of it as a window into your household storage: you can look through folders, upload a file, or bring one back to your device. It is powered by [FileBrowser Quantum](https://github.com/gtsteffaniak/filebrowser), an open-source project under the Apache 2.0 license.

## Open your files

On your home network, open [home.arpa](https://home.arpa) and choose the files portal, or visit [files.home.arpa](https://files.home.arpa) directly. Sign in with your File Browser account if prompted.

Away from home, use the same address after connecting through [Tailscale with split DNS](tailscale.md).

## Sign in for the first time

Use `owner` as your username. Your initial password is your HomeServer's factory access key, printed on the sticker on your device. If you have changed your File Browser password, use the one you chose instead.

You can change your File Browser password anytime in Account Settings. Your change persists across restarts.

## Your NAS folders

File Browser opens the `NAS` source at `/mnt/nas`, including your `books`, `media`, `music`, and `photos` folders. These are the same files available through the Samba `nas` share, with the same `owner` file ownership.

!!! tip "Before you tidy"
    Moving or deleting a file changes your stored copy. Check the destination and keep a separate backup of anything important before reorganizing.

!!! example "Try it"
    Create a clearly named folder and upload a small file you want to find from another device. Open the folder again to check that it arrived.

!!! note "For the assistant"
    File Browser is at `https://files.home.arpa`. Ask before uploading, moving, sharing, or deleting files; never request sign-in details in chat.

## Technical reference

The `filebrowser.service` systemd service runs as `owner:owner` over `/mnt/nas`. Its configuration is `/etc/filebrowser/config.yaml`, and its database is `/etc/filebrowser/filebrowser.sqlite`. An administrator can view service logs with `journalctl -u filebrowser.service`.
