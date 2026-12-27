# Calibre Web

Calibre Web gives your household a shelf for e-books on your HomeServer. Browse your collection by title or author, then open a book or download it to a device you like to read on.

## Open your library

On your home network, open [home.arpa](https://home.arpa) and choose the books portal, or visit [books.home.arpa](https://books.home.arpa) directly.

Use `admin` as your username. Your initial password is your HomeServer's factory access key, printed on the sticker on your device. If you have changed your Calibre Web password, use the one you chose instead. Your library at `/mnt/nas/books` is already connected.

When you are away, connect through [Tailscale with split DNS](tailscale.md) to use the same home address.

## Add books to your library

Place new DRM-free e-books (`.epub`, `.pdf`, `.mobi`, `.azw`, `.azw3`) into `/mnt/nas/books/upload` using either the **Upload** tab on [home.arpa](https://home.arpa) or your shared network drive. Your HomeServer watches `/mnt/nas/books/upload` automatically, imports each new book into `/mnt/nas/books`, removes the processed upload copy, and moves any unreadable file into `/mnt/nas/books/upload/.failed`.

!!! warning "Do not upload from inside Calibre Web"
    Always drop new books into `/mnt/nas/books/upload`. Uploading from inside Calibre Web's web interface bypasses your HomeServer's book importer and will not sync properly with your library.

!!! tip "Make the shelf your own"
    Once a book appears in Calibre Web, edit its title, author, shelf, or cover inside Calibre Web so it is easy for everyone in the house to find.

!!! info "A library needs a second copy"
    Your books and their catalog are worth backing up together. See [how your backups work](../../how/backups.md) before making major changes.

!!! note "For the assistant"
    The library address is `https://books.home.arpa`; the initial username is `admin`. The sole supported book upload path is `/mnt/nas/books/upload` (via the HomeServer Upload tab or Samba), which triggers automatic `calibredb` ingestion into `/mnt/nas/books` (quarantining unreadable files to `/mnt/nas/books/upload/.failed`). Never instruct an owner to upload books from inside the Calibre Web UI. Ask before changing the library or accounts, and never request or disclose credentials in chat.
