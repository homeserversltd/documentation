# Your manual

This manual is on your box. It works without the internet.

- **HomeServer:** `https://docs.home.arpa`
- **HomeSI:** `http://localhost:8005` on the box (or `/manual/` on your HomeSI web screen)
- **HomeTV:** `http://localhost:8005` on the box

The title at the top of this page names your box.

## Where to go

- **Start here** in the bar at the top: set up your box.
- **Use your box** in the bar at the top: one page for each thing your box does.
- **How it works**: the rules that are the same on every box.
    - [One door for every button](how/one-door.md)
    - [Updates](how/updates.md)
    - [Three parts update together](how/pinned-set.md)
    - [Your PIN](how/pin.md)
- **Look up**: [Words used in this manual](glossary.md) and [Software and source code](how/software-and-source.md)

!!! note "For the assistant"
    1. Search this box's manual with `GET /api/v1/docs/search?q=<topic>`.
    2. Follow the returned `doors` and read a page using its `read_url` (`GET /api/v1/docs/<page>`).

## See also

- [One door for every button](how/one-door.md)
- [Updates](how/updates.md)
- [Words used in this manual](glossary.md)
