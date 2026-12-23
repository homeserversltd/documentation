# Custom themes and wallpapers

Your HomeTV or HomeSI can feel more like yours. A theme brings a set of colors to the desktop, while a wallpaper puts your chosen picture behind your windows. You can add either one without replacing the supplied files.

## Add a theme

1. Create the folder `~/.local/share/homeserver/themes/` if it does not already exist. The `~` means your home folder.
2. Copy the example below into a plain-text file named `evening-garden.json` in that folder.
3. Open **Settings → Appearance → Theme** and choose **Evening Garden**.
4. Change the colors in your file to make the theme your own. Open Appearance again to choose the updated pack.

System-installed packs live in `/usr/share/homeserver/themes/`. Your personal folder is the easier place to add your own. If a personal pack and a system pack have the same `id`, the personal pack takes precedence. Give your theme a different `id` if you want to keep both choices. Dark Night is the built-in default; its `id` is `dark-night`.

Each pack must be a regular `.json` file no larger than 1 MiB. Use all twelve palette entries and write every color as `#RRGGBB`. Keep the double quotes and commas shown here:

```json
{
  "id": "evening-garden",
  "name": "Evening Garden",
  "color_scheme": "dark",
  "palette": {
    "surface_0": "#0A0A0A",
    "surface_1": "#111827",
    "surface_2": "#1E293B",
    "surface_3": "#323840",
    "outline": "#6B7280",
    "text": "#E0E0E0",
    "text_secondary": "#9CA3AF",
    "accent": "#A78BFA",
    "success": "#10B981",
    "warning": "#FBBF24",
    "error": "#DF0A3F",
    "info": "#90CFF3"
  }
}
```

### Look up: theme fields

| Field | What it means |
|---|---|
| `id` | A unique identifier, 1–64 characters: start with a letter or digit, then use letters, digits, `.`, `_`, or `-`. |
| `name` | The name shown in Settings; use a non-empty name of at most 128 characters. |
| `color_scheme` | Use `"dark"` or `"light"` to tell apps which kind of theme this is. |
| `palette.surface_0` | The deepest background color. |
| `palette.surface_1` | A background for the next layer of surfaces. |
| `palette.surface_2` | A raised surface color. |
| `palette.surface_3` | A higher or highlighted surface color. |
| `palette.outline` | Borders and outlines. |
| `palette.text` | Main text color. |
| `palette.text_secondary` | Quieter, secondary text color. |
| `palette.accent` | Highlight and selection color. |
| `palette.success` | Color for success states. |
| `palette.warning` | Color for warnings. |
| `palette.error` | Color for errors. |
| `palette.info` | Color for informational states. |

If a pack is invalid or unreadable, it is skipped instead of breaking the desktop. The built-in Dark Night remains available unless a valid pack uses its `dark-night` identifier. If your theme does not appear, check the filename, JSON punctuation, all twelve colors, and the field rules above. Keep text and its background distinct enough to read comfortably.

## Add a wallpaper

1. Create `~/Pictures/Wallpapers/` if it does not already exist.
2. Copy your picture into that folder as a regular file, not a shortcut. Use `.png`, `.jpg`, `.jpeg`, or `.webp`.
3. Open **Settings → Appearance → Wallpaper** and choose your picture.

You can also choose installed pictures from `/usr/share/backgrounds/homeserver/`. Put images directly in either folder rather than inside a subfolder.

## What changes together

Your theme coordinates Sway window borders, the Waybar dock, the Wofi app launcher, Dunst notifications, and the Kitty terminal. It also supplies colors to GTK 3 and GTK 4 apps, and KDE/Qt apps such as Dolphin, Kate, and Konsole. Your wallpaper choice updates the Sway desktop background through `swaybg`. Some apps may apply the new look when they next open.

!!! note "For the assistant"
    Read the current appearance with `POST /api/v1/settings/appearance/read`. Ask before making a change; use `POST /api/v1/settings/appearance/set` and check the result.
