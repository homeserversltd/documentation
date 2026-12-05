# Controlling your screens with Sway

Every Sovereign Three box with a screen runs **Sway** — and that choice was deliberate. Instead of locking your windows behind a black box that only a mouse can poke, Sway gives you and your **HomeSI assistant** a clean, direct **IPC door (`swaymsg`)** and one built-in Wayland screenshot tool (**`grim`**) across your whole stack.

That means your assistant (or your own scripts) can focus a window, switch workspaces, open a settings screen, drive controls cleanly, and take a screenshot to verify what is actually on screen — without fragile blind coordinate clicking.

!!! info "Why Sway across every screen?"
    Traditional desktop environments make automation guess where a button might be on screen. Sway exposes the live window tree directly over a local Unix socket (`SWAYSOCK`): every window's exact title, application ID, workspace, focus state, and pixel geometry (`x`, `y`, `width`, `height`) is readable in one JSON call.

## What you and your assistant can do

=== "Inspect & switch windows (`swaymsg`)"
    - **List every open window and its exact geometry:** `swaymsg -t get_tree`
    - **Focus a window by application ID:** `swaymsg '[app_id="..."] focus'`
    - **Switch workspace:** `swaymsg 'workspace 1'`
    - **Close a window cleanly:** `swaymsg '[con_id=N] kill'`

=== "Take screenshots (`grim`)"
    - **Full screen:** `grim /tmp/screen.png`
    - **One exact window** (using the `rect` coordinates from `swaymsg -t get_tree`):
      `grim -g "${X},${Y} ${W}x${H}" /tmp/window.png`
    - Your Sovereign Three appliances standardize on **`grim`** as the one Wayland screenshot utility across every screen.

=== "Drive controls (`wtype` & AT-SPI)"
    - **Send keyboard navigation** with `wtype` (wait briefly for Sway to attach the virtual keyboard, and chain multi-key sequences in one call):
      `wtype -s 500 -k Tab -s 150 -k Down -s 150 -k Return`
    - **Press GTK4 buttons directly** through the accessibility bus (`AT-SPI` `Action.DoAction(0)`).

!!! tip "Open a single Settings page on its own"
    When you or your assistant want to jump straight to one Settings panel (such as `backups`, `appearance`, or `display`), launch it standalone:

    ```bash
    PYTHONPATH=/opt/sbin/source /usr/bin/python3 \
      /opt/sbin/source/agathodaimon/gui/shell/index.py --standalone-plug backups
    ```

!!! note "For the assistant"
    These steps are for an assistant inside the owner's own session; on a HomeSI, the assistant runs under its own account and has its own page in the HomeSI manual.

    1. Discover the live session sockets under `/run/user/$(id -u)/` before calling `swaymsg`, `wtype`, or `grim`:
       - `SWAYSOCK="$(command ls /run/user/$(id -u)/sway-ipc.*.sock 2>/dev/null | head -1)"`
       - `WAYLAND_DISPLAY="$(command ls /run/user/$(id -u)/wayland-* 2>/dev/null | grep -v '\.lock$' | head -1 | xargs -r basename)"`
       - `DBUS_SESSION_BUS_ADDRESS="unix:path=/run/user/$(id -u)/bus"`
    2. Use `swaymsg -t get_tree` for window focus, workspace, and exact `rect` geometry — never guess click coordinates.
    3. Use `grim` (full screen or `-g "${X},${Y} ${W}x${H}"`) to verify rendered pixels after layout settles, and remove temporary `/tmp/*.png` captures when done.
    4. GTK4 list rows expose no AT-SPI action; drive rows with one chained `wtype` run (`Tab Tab`, `Down`×n, `Return`, `Right`).
