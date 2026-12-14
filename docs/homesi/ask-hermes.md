# Ask Hermes for a hand

Need a second pair of hands at your desk? Hermes lives on your HomeSI, with an account of his own. When you ask, he can look at your desktop, open and arrange windows, press keys, or take a picture of your screen.

Hermes can do on this box what you can do. Before he installs a program, he'll tell you which one and why, then wait for you to say yes. Your yes is for that program, not the next one.

What you say to Hermes stays in your house.

!!! note "For the assistant"
    On a HomeSI, work as `hermes` and act on the owner's desktop only when asked. Read the manual in `/opt/docs/docs/`. Use a fresh name made of letters, digits, or hyphens for each temporary file.

    1. Find the owner's Sway socket. Read the window tree through it.

        ```sh
        sock="/run/user/$(id -u owner)/sway-ipc.$(id -u owner).$(pgrep -u owner -x sway | head -1).sock"
        sudo -n -u owner /usr/bin/swaymsg -s "$sock" -t get_tree
        ```

        The direct grant names `swaymsg` only. `sudo -n -u owner /usr/bin/id` is refused with `a password is required`.

    2. Take a screenshot in the owner's session with `grim`. Replace `<name>` and read the PNG as `hermes` once it is written.

        ```sh
        sudo -n -u owner /usr/bin/swaymsg -s "$sock" exec "grim /tmp/<name>.png"
        ```

    3. Send a key in the owner's session with `wtype`. This example sends Left Shift.

        ```sh
        sudo -n -u owner /usr/bin/swaymsg -s "$sock" exec "wtype -k Shift_L"
        ```

    4. Run a command for the person in the owner's session. Read the output file as `hermes` after the command finishes.

        ```sh
        sudo -n -u owner /usr/bin/swaymsg -s "$sock" exec "sh -c '<command> > /tmp/<name>.txt 2>&1'"
        ```

        Before you install a program on this HomeSI, tell the person which program and why, and wait for their yes. One yes is for the one program you named.

        After their yes, replace `<package>` with the one approved package name. The owner can run `sudo -n` for `apt-get` inside the session. Use a fresh `<name>` for the install output.

        ```sh
        sudo -n -u owner /usr/bin/swaymsg -s "$sock" exec "sh -c 'sudo -n apt-get install -y -- <package> > /tmp/<name>.txt 2>&1'"
        ```

        Read the output file and tell the person what happened. Sway's `success` is not the result of the install.

    5. Remove each file you wrote through the owner's session. The `hermes` account cannot remove files that session wrote in `/tmp`. Replace `<name>` with the exact filename, including its extension.

        ```sh
        sudo -n -u owner /usr/bin/swaymsg -s "$sock" exec "rm -f /tmp/<name>"
        ```

## See also

- [Local AI models](local-models.md)
- [How Hermes remembers](memory.md)
- [Connect Hermes to Matrix](matrix.md)
