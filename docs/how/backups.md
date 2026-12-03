# How your backups work

Think of your HomeServer as the family vault — one calm, central place where everything that matters lives, and one quiet nightly routine that makes sure no single broken drive or lost room can take your memories away.

Instead of asking you to set up separate cloud accounts and backup timers on every box in your house, your **HomeServer conducts one simple river** every night:

```mermaid
flowchart TD
    TV["HomeTV\n(chosen local folders)"] -->|"Stage 1 · additive copy"| NAS
    SI["HomeSI\n(chosen local folders)"] -->|"Stage 1 · additive copy"| NAS
    NAS["Drive 1 · Primary NAS\n(HomeServer /mnt/nas)"] -->|"Stage 2 · mirror"| D2["Drive 2 · Local Backup\n(plugged into HomeServer)"]
    NAS -->|"Stage 2 · mirror across rooms"| D3["Drive 3 · Remote Backup\n(plugged into HomeTV or HomeSI)"]
    NAS -.->|"Stage 3 · optional 4th copy"| B2["Backblaze B2\n(encrypted off-site)"]
```

## Why three copies across your house?

Every hard drive eventually wears out — even a great one. A single drive has roughly a 1-in-50 to 1-in-100 chance of failing in a given year. Put your files on **three independent drives** (your Primary NAS, a Local Backup drive on HomeServer, and a Remote Backup drive plugged into your HomeTV or HomeSI in another room), and the odds of all three failing together drop to roughly **one in a million**.

Placing that third drive in another room protects against more than hardware wear — a spilled drink, a bad power strip, or a damaged shelf won't take every copy at once. Adding an optional **Backblaze B2** bucket on your HomeServer gives you a fourth encrypted copy off-site, protecting against losing the whole building.

!!! info "What's happening under the hood"
    - **HomeServer is the one conductor:** You set **one** schedule on your HomeServer (for example, Daily at 02:00). Your HomeTV and HomeSI never need their own backup clocks or cloud passwords.
    - **Additive copies from other boxes:** When your HomeTV or HomeSI copies chosen folders to your HomeServer, it copies new and changed files into `/mnt/nas/boxes/<box>/` and **never auto-deletes** files on either side.
    - **Offline boxes are harmless:** If your HomeTV is unplugged or traveling with you, your HomeServer skips it cleanly and still finishes backing up your NAS to your backup drives and Backblaze B2.

## Setting up your three-drive river

=== "HomeServer"
    1. Plug in your **Primary NAS** drive and your **Local Backup** drive, then open **Backups** at `https://home.arpa`.
    2. Set up both drives when prompted.
    3. To add a third drive in another room, click **Add a drive in another room**, pick your HomeTV or HomeSI, and click **Ask**.
    4. Set your single nightly schedule under **Schedule** (Daily at 02:00 is a great default).
    5. *(Optional)* Add a **Backblaze B2** bucket for an encrypted off-site fourth copy — managed in this one place, with one key.

=== "HomeTV"
    1. Plug a spare USB drive into your HomeTV if you want it to hold a third copy of your HomeServer NAS.
    2. When your HomeServer asks to use that drive, open **Settings → Backups** (or click the bell notification), pick the drive, press **Yes**, and enter your PIN once to format and lock it in.
    3. In **Settings → Backups**, under **Folders saved to HomeServer**, click **Choose folders** to pick any personal folders (such as `Pictures` or `Documents`) you want copied onto your HomeServer automatically.
    4. Want a copy right away? Click **Copy to HomeServer now**.

=== "HomeSI"
    1. Open your HomeSI page, unlock **Admin Mode**, and open the **Backups** tab.
    2. Under **Folders saved to HomeServer**, click **Choose folders** to pick the local folders you want copied onto your HomeServer automatically, or press **Copy to HomeServer now** anytime.
    3. If you plugged a USB backup drive into your HomeSI, accept your HomeServer's pairing request right below it on the same tab.

!!! tip "Keep long-term files on your NAS"
    Your HomeServer NAS is still the best home for your family's photos, movies, music, and documents. **Folders saved to HomeServer** is your safety net for the files that start out on your HomeTV or HomeSI — once they land on the NAS, your HomeServer automatically protects them across your backup drives and Backblaze B2.

!!! note "For the assistant"
    1. HomeServer alone serves `/api/v1/storage/backup/backblaze/*` and `/api/v1/storage/backup/box-sync/receive`; HomeSI and HomeTV carry no `restic` and no direct Backblaze B2 doors.
    2. Satellites expose `/api/v1/storage/backup/local-folders/list`, `/api/v1/storage/backup/box-sync/folders`, and `/api/v1/storage/backup/box-sync/push` (additive-only `rsync` over Caduceus HTTP upgrade; `--delete` is refused).
    3. HomeServer's nightly backup schedule runs Stage 1 collection (`box-sync-push` over Ruyi road) in its own bounded pre-stage ahead of local NAS mirroring, paired backup-drive pulls, and Backblaze B2 upload.
