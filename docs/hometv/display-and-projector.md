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
    With the owner's approval for changes, use `settings/display/read`, `settings/display/set`, `settings/display/apply`, `settings/display/hdr/set`, `settings/display/adaptive-sync/set`, and `settings/display/hdmi-hold/read`, `settings/display/hdmi-hold/hold`, `settings/display/hdmi-hold/release`. For PJLink use `display/projector/scan`, `display/projector/products`, and `display/projector/power`. Read back the resulting state; do not assume a projector or display supports a feature.
