# Safe mode and Developer mode

Your box ships in **Safe mode**, the recommended choice for everyday use. It gives updates time to settle and keeps a safety net ready. When you want the newest releases right away, you can choose **Developer mode** instead.

```text
  Safe mode
  Signed Fire Seal -> check -> update -> snag? -> automatic rollback
  External packages -> wait at least 7 days -> update

  Developer mode
  Newest release -> update right away -> snag? -> no automatic rollback
  External packages -> update immediately
```

| | Safe mode | Developer mode |
| --- | --- | --- |
| Core system updates | Follow the signed Fire Seal's tested set | Follow the newest releases right away |
| If an update fails | Automatically roll back protected parts | No automatic rollback |
| External packages | Wait at least 7 days; skip yanked releases | Update immediately |
| Best for | Everyday use and a steadier pace | Trying the newest releases and handling snags yourself |

## What Safe mode protects

Think of the **Fire Seal** as a signed list of parts that have been tested together. Safe mode follows that set for your core system. If an update hits a snag, the protected parts can automatically roll back to their earlier working state.

External packages, such as Python or npm packages, wait at least seven days before they reach your box. That gives brand-new broken releases time to settle, and yanked releases are skipped. Your box will not downgrade a package that is already newer.

Choose Safe mode when you want a steadier update path and a safety net for everyday use.

## What Developer mode changes

Developer mode follows the newest releases right away, including external packages. If an update step fails, there is no automatic rollback. Choose it when you want to try the latest changes and are comfortable investigating a snag yourself.

!!! info "Your things stay yours"
    In both modes, updates never wipe your personal files, including movies, photos, documents, and backups. Your custom configuration edits stay yours too.

## How to switch modes

You can change your mind whenever the other pace suits you better. Changing a mode requires your Admin PIN.

- **HomeServer:** Open Admin → Updates → Update Manager → Modules tab to change the mode.
- **HomeSI:** Open Admin → Updates and use the Safe mode switch.
- **HomeTV:** Open Settings → Updates and use the Safe mode switch.

!!! note "For the assistant"
    Observe the current Safe mode modules without changing them: send `POST /api/v1/update/module-mode/read` with `{}`, or run `caduceus update module-mode read`.

    To switch the whole core set, send `POST /api/v1/update/module-mode/set` with `{"module": "harmonia", "mode": "safe"}` or `{"module": "harmonia", "mode": "developer"}`. The corresponding CLI command is `caduceus update module-mode set`. Never change update mode without the owner's explicit confirmation and PIN.
