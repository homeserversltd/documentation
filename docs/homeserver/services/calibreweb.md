# Calibre Web

Calibre Web gives your household a shelf for e-books on your HomeServer. Browse your collection by title or author, then open a book or download it to a device you like to read on.

## Open your library

On your home network, open [home.arpa](https://home.arpa) and choose the books portal, or visit [books.home.arpa](https://books.home.arpa) directly.

Use `admin` as your username. Your initial password is your HomeServer's factory access key, printed on the sticker on your device. If you have changed your Calibre Web password, use the one you chose instead. Your library at `/mnt/nas/books` is already connected.

When you are away, connect through [Tailscale with split DNS](tailscale.md) to use the same home address.

!!! tip "Make the shelf your own"
    Add useful titles, authors, and covers to your library so that a book is easy to find again. Uploads may need to be enabled in the app's settings and for your account.

!!! info "A library needs a second copy"
    Your books and their catalog are worth backing up together. See [how your backups work](../../how/backups.md) before making major changes.

!!! note "For the assistant"
    The library address is `https://books.home.arpa`; the initial username is `admin`. Ask before changing the library or accounts, and never request or disclose credentials in chat.
