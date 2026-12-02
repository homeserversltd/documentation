# Set up your storage

!!! warning "Not yet checked against the current screens"
    These steps come from the printed setup guide. The website on your box has changed since that guide was printed. A name or a button can be different. This page will be checked and corrected.

Your HomeServer needs a storage drive for its main services. Use the prepared drive, or your own USB drive.

## A prepared drive

1. Put the drive in any USB port.

The drive is ready.

## Your own drive

1. Put the drive in any USB port.
2. Open `https://home.arpa` and sign in with your PIN.
3. Open the storage controls.
4. Format the drive, or encrypt it. Encryption uses the storage key in your vault.
5. Unlock the drive, if it is encrypted.
6. Mount the drive as your main storage.
7. Press **Setup NAS**. This makes the folders and permissions that the services need.

## A second drive for backup

1. Do the steps above for the second drive. Mount it as your backup storage.
2. Press **Sync Now** to make the first backup.
3. Set the automatic backup time.

After a restart, the HomeServer unlocks and mounts the first two drives by itself.

!!! note
    **Setup NAS** is there whenever a drive is connected. Press it again to put the folder permissions back to their first state.
