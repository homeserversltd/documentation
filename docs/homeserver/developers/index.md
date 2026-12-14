# Developer documentation

Welcome! These pages introduce the HomeServer's configuration and some older development workflows. They can help you find your way around while keeping household settings under the box's care.

## Platform configuration

The [configuration guide](config.json.md) explains `/etc/appliance/config.json`, its birth-sealed factory mirror, and the HomeServer portal registry. Caduceus is the sole live writer of the configuration; please don't edit or deploy that file by hand.

## Adding a portal

A portal links to a service or page; it does not install the service. Once the service is available, use the [Portals tab in Admin Mode](../../admin/portals.md) to add its link. Developers can also use Caduceus on `127.0.0.1:3014`: `PUT /api/v1/portals/{slug}` adds or updates an entry, and `GET /api/v1/portals` lets you read it back. `DELETE /api/v1/portals/{slug}` removes a portal you added; portals born with the box cannot be deleted.

## Older development workflow

The [SMB development workflow](smb-development.md) describes an older way to work with files. It is not a way to edit or deploy `/etc/appliance/config.json`; use the box's controls or Caduceus for configuration changes instead.