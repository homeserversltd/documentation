# Samba (Network Shares)

Your NAS can feel like another folder on your computer. Samba makes shared folders available to file managers across your home network, so you can browse your household files without opening a browser first.

First connect your computer to your home network and make sure your [storage is ready](../start/set-up-storage.md). Then use the address for your computer:

=== "Windows"
    Open File Explorer and enter `\\home.arpa` in its address bar.

=== "macOS"
    In Finder, choose **Go → Connect to Server** and enter `smb://home.arpa`.

=== "Linux"
    In your file manager's network or server connection field, enter `smb://home.arpa`.

Choose a shared folder and, if asked, sign in with the account details for your share. Never share them in a chat.

!!! tip "A share is not a backup"
    Your file manager is showing files on the NAS. Keep another copy using [your backup plan](../../how/backups.md), especially before reorganizing important files.

!!! note "For the assistant"
    The HomeServer's SMB address is `smb://home.arpa` (`\\home.arpa` on Windows). Ask before changing or deleting shared files; never request sign-in details in chat.
