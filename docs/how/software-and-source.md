# Software and source code

Curious about what's running on your box? It runs Debian alongside software we ship separately. Here's how to see what you have, find out who made it, and get the source for the version we shipped.

## Debian packages

| What you want to know | What to run in a terminal on your box |
| --- | --- |
| Which packages and versions are on my box? | `dpkg-query -W` |
| Who wrote a package, and what licence does it use? | `less /usr/share/doc/<package>/copyright` |
| Which Debian source package and version built it? | `dpkg-query -W -f='${source:Package} ${source:Version}\n' <package>` |
| How do I download the Debian source? | `apt source <package>` looks it up; use `apt source <source-package>=<source-version>` to fetch the exact version shown above. |

Replace `<package>` with a name from your box's package list. APT needs Debian source repositories enabled (`deb-src`) and the requested version must still be available there. Without an explicit version, APT can fetch a newer one. If you can't find the matching source, ask us below.

## Programs installed separately

Some programs are installed as ready-to-run releases rather than Debian packages, so they won't appear in the package list. Run `ls -l /usr/local/bin /opt/` to see program files, links, and folders there. If you want the source for one of those programs, tell us its name or path and any version you know. We can help identify it if you're not sure.

## Our public code

You can browse our repositories on [GitHub](https://github.com/homeserversltd):

- [caduceus](https://github.com/homeserversltd/caduceus)
- [coronatio](https://github.com/homeserversltd/coronatio)
- [documentation](https://github.com/homeserversltd/documentation)
- [harmonia](https://github.com/homeserversltd/harmonia)
- [keyman](https://github.com/homeserversltd/keyman)
- [noesis](https://github.com/homeserversltd/noesis)
- [rebis](https://github.com/homeserversltd/rebis)
- [sbin](https://github.com/homeserversltd/sbin)

These links let you browse the code as it is today. The offer below is for the exact version we shipped, not just the latest code in a repository.

## Our written offer

HOMESERVER LLC offers to provide the **complete corresponding source code for the exact version of the software we shipped on your appliance**, including the changes and build scripts needed to build that version. This written offer is valid for **at least three years from the last time we shipped that version**.

To request the source, email [support@arpaservers.com](mailto:support@arpaservers.com). Tell us which appliance you have and which software you'd like. If you know the package version or the program's file path, include it so we can match what you received. You can also find us at [arpaservers.com](https://arpaservers.com).
