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
- **Look up**: [CLI and API](cli-and-api.md), [Words used in this manual](glossary.md) and [Software and source code](how/software-and-source.md)

!!! note "For the assistant"
    1. Use this box's local Caduceus base URL: `http://127.0.0.1:8787` on HomeSI and HomeTV, or `http://127.0.0.1:3014` on HomeServer.
    2. Search this box's manual with `GET <base>/api/v1/docs/search?q=<topic>`.
    3. Follow the returned `doors` and read a page using its `read_url` (`GET <base>/api/v1/docs/<page>`).
    4. See [CLI and API](cli-and-api.md) for local discovery, request formats, and PIN handling.

## See also

- [One door for every button](how/one-door.md)
- [Updates](how/updates.md)
- [Words used in this manual](glossary.md)
