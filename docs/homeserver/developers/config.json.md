# HomeServer configuration

Your HomeServer keeps its household settings in `/etc/appliance/config.json`. This is the mutable configuration: it can change as you manage your box. The birth-sealed, immutable `/etc/appliance/config.factory` is a mirror of the configuration as it was when the box was born.

Please don't hand-edit `/etc/appliance/config.json`. Caduceus is its sole live writer, so use the available controls or Caduceus doors to make changes safely.

## Portals

A portal is a link to a service or page. On HomeServer, the portal list lives at `tabs.portals.data.portals` in `/etc/appliance/config.json`. You can manage it from the [Portals tab in Admin Mode](../../admin/portals.md), or through Caduceus on `127.0.0.1:3014`.

| Method and path | Purpose |
| --- | --- |
| `GET /api/v1/portals` | Read the portal list. |
| `PUT /api/v1/portals/{slug}` | Add or update a portal. |
| `DELETE /api/v1/portals/{slug}` | Remove a portal you added. |

The slug comes from the portal's name: lowercase it and replace each run of non-alphanumeric characters with a hyphen. The slug in a PUT path must match the name in the entry. PUT and DELETE are administrative actions. After a change, read the list again to check the result.

Portals that came with your box are native: their names are recorded in the factory mirror, and they cannot be deleted. A portal is a link; adding one does not install the service behind it.

The old `homeserver.json` is retired and does not exist on current HomeServer appliances.

!!! note "For the assistant"
    `/etc/appliance/config.json` is the mutable configuration; `/etc/appliance/config.factory` is the immutable factory mirror. Use the available controls or Caduceus doors rather than hand-editing the live configuration.