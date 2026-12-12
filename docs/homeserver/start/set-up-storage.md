# Set up your storage

Your HomeServer keeps its brains on its internal system drive, and keeps all your personal media and files on a USB storage drive. That way your photos, movies, music, and backups live on space you can see, swap, and grow whenever you like.

## Connect your main drive

Pick whichever drive you have in hand:

=== "A prepared drive (from your box)"

    1. Plug the drive into any USB port on your HomeServer.
    2. Open your HomeServer screen and check that your NAS is ready before using your services.

=== "Your own USB drive"

    1. Plug your USB drive into any USB port on your HomeServer.
    2. Open `https://home.arpa`, unlock the vault if prompted, and enter **Admin Mode**.
    3. Open the drive controls and select the drive you intend to use.
    4. Choose **Make this my NAS** and read the on-screen details before confirming. Preparing a drive can erase its existing contents, so keep a separate copy first.
    5. Check that the drive is shown as your NAS and is ready at `/mnt/nas`.

!!! info "A home for your files"
    Your NAS is the shared storage neighborhood your services use for movies, music, photos, and documents. Check the drive's identity and the screen's warning before any preparation step.

## Add a second drive for automatic backups

Want extra peace of mind? Plug in a second USB drive and let your HomeServer keep a fresh copy of everything automatically:

1. Select the second drive in the drive controls and choose **Use as backup drive**. Read any warning before confirming.
2. Open the **Backups** tab in Admin Mode and look under **In this box**.
3. When available, choose **Sync now** to start a copy, or **Schedule** to choose when copies run.
4. Check the displayed result and recent activity; a scheduled job alone does not prove a copy completed.

!!! tip "More places for a copy"
    [How your backups work](../../how/backups.md) explains local, another-room, and optional off-site copies.
