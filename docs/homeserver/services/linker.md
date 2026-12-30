# Linker

A movie can belong in your library while its download stays where it is. Linker lets you put another name for the same file in a different folder on your NAS, without filling the drive with a second copy.

## Gather, walk, and drop

1. Open [home.arpa](https://home.arpa) and enter **Admin Mode**.
2. Open the **Linker** tab and browse the folders under `/mnt/nas`.
3. Tick the files you want; they travel in your pocket as you move between folders.
4. Open the destination folder and choose **drop here**. Linker places links there without overwriting existing files.

!!! info "One file, two shelves"
    A hardlink is another name for the same file, not an independent backup. Changes to the file are visible through either name. Keep a separate backup of anything important.

!!! tip "Take your time with delete"
    Linker asks you to review a deletion and will not delete a file's last link from this tab. Check the names before confirming.

!!! note "For the assistant"
    - **Read:** Use `GET /api/v1/linker/browse` or `POST /api/v1/linker/browse`. For `GET /api/v1/linker/hardlink-scan`, pass `path` as a URL query parameter and use the current document’s attendance.
    - **Change:** Get explicit owner consent for the exact links and destination before `POST /api/v1/linker/deploy`, or for the exact entries before `POST /api/v1/linker/delete`. Inspect the result rather than assuming success.
