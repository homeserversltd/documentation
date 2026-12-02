# Set up your storage

Your HomeServer keeps its brains on its internal system drive, and keeps all your personal media and files on a USB storage drive. That way your photos, movies, music, and backups live on space you can see, swap, and grow whenever you like.

!!! warning "Not yet checked against the current screens"
    These steps come from the printed setup guide. Your HomeServer's website has evolved since that booklet was printed, so a button name or label might look slightly different on screen. We are checking and updating every screen step.

## Connect your main drive

Pick whichever drive you have in hand:

=== "A prepared drive (from your box)"

    1. Plug the drive into any USB port on your HomeServer.
    2. That's it — your prepared drive is already formatted and ready to roll!

=== "Your own USB drive"

    1. Plug your USB drive into any USB port on your HomeServer.
    2. Open `https://home.arpa` in a browser and sign in with your PIN.
    3. Open the storage controls.
    4. **Format the drive** — or **encrypt it** if you want your files scrambled at rest (encryption automatically uses the storage key kept safely in your vault).
    5. If you chose encryption, click to **unlock** the drive.
    6. **Mount** the drive as your main storage.
    7. Press **Setup NAS**.

!!! info "What does Setup NAS actually do?"
    Every service on your HomeServer — Jellyfin for movies, Navidrome for music, Piwigo for photos, File Browser for documents — expects neat, well-labeled folders with the right permissions. **Setup NAS** creates that whole folder neighborhood for you in one click. You can even press it again later if permissions ever get out of sorts, and it will tidy them right back up without erasing your files.

## Add a second drive for automatic backups

Want extra peace of mind? Plug in a second USB drive and let your HomeServer keep a fresh copy of everything automatically:

1. Follow the steps above for your second drive, and mount it as your **backup storage**.
2. Press **Sync Now** to make your very first backup copy.
3. Pick a time of day for automatic backups, and let your HomeServer handle it from there.

!!! tip "Automatic after restarts"
    Once you have set up your drives, your HomeServer remembers the first two drives and automatically unlocks and mounts them after a restart as soon as your vault is open.
