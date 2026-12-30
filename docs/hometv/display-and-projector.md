# Display and projector

A comfortable picture makes the whole room feel right. Whether your screen is a television or a projector, start with a setting it supports and adjust from there.

## Make the picture fit

1. Open Settings and choose **Displays**.
2. Choose the display, then pick its **Resolution** and **Scale**. Scale makes the whole desktop larger or smaller; fractional scale is disabled on this system.
3. If the display reports support, use **HDR** for a wider range of picture detail or **Adaptive sync** for a variable refresh rate. If a control is unavailable, the display has not reported support for it.

!!! tip "A little at a time"
    Try a resolution your television recommends first. If text alone needs to be larger, Appearance has a separate text-size control.

## HDMI Hold and projectors

HDMI Hold can keep a display link held while you manage the screen; ask your assistant to read its state, hold it, or release it when needed. It is separate from the ordinary Displays controls.

A network-connected projector that speaks PJLink can be discovered and its power controlled through the box's projector controls. Ask your assistant to scan for a projector or check its power; make sure the projector is reachable on your network first. Availability depends on the projector and its network setup.

!!! note "For the assistant"
    Read with `POST /api/v1/settings/display/read` or `POST /api/v1/settings/display/hdmi-hold/read`. For changes, get the owner's approval before using `POST /api/v1/settings/display/set`, `POST /api/v1/settings/display/apply`, `POST /api/v1/settings/display/hdr/set`, `POST /api/v1/settings/display/adaptive-sync/set`, `POST /api/v1/settings/display/hdmi-hold/hold`, or `POST /api/v1/settings/display/hdmi-hold/release`.

    | Projector task | CLI | HTTP |
    | --- | --- | --- |
    | Check a projector's identity by device ID | `caduceus pjlink scan` | `POST /api/v1/network/pjlink-projector-device/verify-the-product-identity-of-a-pjlink-projector-over-the-wire-by-its-device-id` |
    | List configured projectors | `caduceus pjlink devices` | `POST /api/v1/network/pjlink-projector-device/list-the-pjlink-projectors-declared-in-the-carapace-profile` |
    | List known products | `caduceus pjlink known-products` | `POST /api/v1/network/pjlink-projector-catalog/list-the-known-projector-products-in-the-catalog-store` |
    | Read power by device ID | `caduceus pjlink power status` | `POST /api/v1/network/pjlink-projector-power/read-the-power-state-of-a-pjlink-projector-by-its-device-id` |
    | Change power by device ID, with owner approval | — | `POST /api/v1/network/pjlink-projector-power/set-the-power-state-of-a-pjlink-projector-to-on-or-off-by-its-device-id` |

    Read back the result; do not assume the projector or display supports a feature.
