# Add or remove a portal

A portal is a tile on the Portals tab. Press it and you go to a page or a service in your home. You add and remove portals in Admin Mode, and a HomeServer can hide them too.

## Add a portal

1. Turn on Admin Mode and enter your PIN.
2. Press **Add Portal**.
3. Fill in the form, then press **Add Portal** again.

**Name** is what the tile says. It needs a letter or a number, and two portals can't share a name.

**Description** is one short line under the name. A HomeServer asks for one.

**Address on your home network** is where the tile takes you at home, like `https://jellyfin.home.arpa`. A HomeServer needs it to start with `http://` or `https://`. A HomeSI also takes a page on the box itself, like `/manual/`.

**Kind** says what sits behind the tile:

- **Just a link** opens a page. There is nothing on the box to watch.
- **App on this box** is a standard systemd service that runs on the box all the time, and the box keeps an eye on it. Because systemd manages its lifecycle, it can be started, stopped, and restarted cleanly on its own without rebooting the box. On a HomeServer, Admin Mode shows buttons on its tile to start, stop and restart it, to turn it on or off at boot, and to check its status.
- **Script-started** is a systemd one-shot started by a setup script whose changes aren't cleanly reversible on the fly. When you change or stop it, you have to restart the whole box to reset its state cleanly, and a HomeServer's tile says so.

Under **More options**, an app or script-started portal takes two more answers. **Programs that run it** are the background programs behind the app, like `jellyfin`; separate several with commas. **Port** is the number the app listens on, like `8096`, from 1 to 65535. A HomeServer needs at least one program and a port for these two kinds. A HomeSI also has **Address from outside your home**, which it uses only when the home address is empty.

If the name is already taken, the form asks you to pick another. If Admin Mode has ended, it asks for your PIN again. If your box can't save the portal right then, the form says so and keeps what you typed, so you can try again in a moment.

## Hide or delete a portal

On a HomeServer, the eye on a tile hides or shows it. A portal you added has a **Delete portal** button, and the box asks you to confirm before it goes. The portals that come with your box can't be deleted.
