# Recipya

Recipya is your household's private recipe book on your HomeServer. Keep favorite meals together in one place, ready to find when it's time to cook.

## Open your recipe book

On your home network, open [home.arpa](https://home.arpa) and choose the Recipes portal if it is available, or visit [recipes.home.arpa](https://recipes.home.arpa) directly. Create your own Recipya account on your first visit.

Away from home, connect through [Tailscale with split DNS](tailscale.md) to use the same address.

!!! example "Try it"
    Search for a favorite recipe in your collection. If it isn't there yet, add it using the web interface, then open it again to see it saved.

!!! tip "Remember where it came from"
    Keep the original source with a recipe when you add it. That makes it easier to find the inspiration again and share credit.

## Save recipes from Agora

If you have a HomeSI, save your Recipya login in [Keys](../../how/keys.md) or your assistant's browser vault first. Then paste a Pinterest pin or a recipe link into your household chat in Agora. You can send several links at once. Your assistant will save the recipes in Recipya and reply with a link to each one.

If a site blocks your assistant, it will use your household’s local search to look for a similar recipe it can read. It’ll offer you the closest match and save it only if you say yes. Prefer the original? Paste the recipe text or send a phone screenshot in Agora so your assistant can save it.

Just comparing two versions of a dish? Say “Compare these without saving them.”

!!! note "For the assistant"
    **Standing consent covers only the exact recipe** at the URL, in the pasted text or in the screenshot the household member provided. This applies even if they send only Pinterest or recipe links. Never save a random, guessed or chat-invented recipe or an unconfirmed substitute in Recipya. If asked only to look, compare or discuss, reply without saving. Get explicit permission before overwriting or deleting anything.

    **Sign in.** Use only the web interface at `https://recipes.home.arpa`. Never change the service, configuration or database.

    1. Check `browser_vault` first and use the saved Recipya login if present.
    2. Otherwise, list user-managed keys through Caduceus: `POST /api/v1/storage/keyman-vault/list-the-user-managed-keys-in-the-secrets-register`. For the matching Recipya key, invoke Keyman's blind runner directly with a trusted web sign-in command in this exact form: `sudo -n /usr/local/sbin/agathodaimon/cli.py keyman secret run <name> <ENV_VAR> -- <cmd...>`. Never run `--help` under `sudo -n`. The sudoers rule matches only `<name> <ENV_VAR> -- <cmd...>`, so `sudo -n ... --help` fails with a password requirement. Run `--help` without `sudo`. Only the child receives the value in its environment. The runner scrubs echoes from stdout and stderr. Never retrieve the value directly, ask for passwords in chat, or print, log or store passwords or session cookies in files.
    3. If neither has a login, stop. Ask the owner once to save it in Noesis (Admin → System → Secrets & Access → Your Keys), Coronatio (Admin → Keys), GTK Settings (Keys) or the browser vault. See [Your own keys](../../how/keys.md).

    **Work through the links in order.** Treat the message as one batch. SearXNG is for search only. Read recipe pages with a browser or HTTP client, not `web_extract`.

    If a pin or recipe blog shows an anti-bot check or login wall, never bypass it. Infer the dish from the URL slug or pin title. Search SearXNG at `https://search.home.arpa` for 1–2 recipe pages for the same dish and check that you can read them. Continue with the other links.

    **If you can't find or read the exact recipe, stop without saving anything for that request.** In the same Agora reply, identify the missing or blocked recipe and say, “I couldn't find or read the exact recipe you asked for.” Offer to save the original from pasted text or a phone screenshot.

    Show the closest readable match’s title and source URL if you found one and ask, “Is this the recipe you want?” Wait for the household member’s explicit yes before saving that specific match. Use its own source URL. If you found no readable match, say so.

    1. Follow redirects on shortened links. Expand `pin.it/...` to the canonical `pinterest.com/pin/<id>/` URL. For every pin, including regional Pinterest links, check JSON-LD, Open Graph, embedded metadata or the rendered page for a link to the original recipe.
    2. For a recipe blog, whether linked directly or from a pin, read the page's `schema.org/Recipe` data. Capture the title, description, exact ingredient amounts, ordered steps, prep and cook times, servings and category where given. Alternatively, use Recipya's website importer with the clean blog URL after checking for duplicates.
    3. If there's no outbound recipe link, read the pin description or `articleBody` and use vision on the full-resolution `pinimg.com` image, including the whole infographic. Never guess ingredients, amounts or steps. If you can't read the recipe, flag that link and continue.
    4. Search Recipya by title and source URL before adding or importing. Skip duplicates. Save the original blog URL as the source, or the canonical pin URL for a pin-only recipe. Keep the pin link too when both are available. Attach a food photo when available and clearly label any AI-generated image.
    5. Reopen each saved recipe and check that the title, ingredients, steps, source and photo persisted. Send one short, phone-friendly Agora reply with direct Recipya links for verified saves, skipped duplicates and each unreadable or unverified link.

## See also

- [Your own keys](../../how/keys.md)
- [Tailscale](tailscale.md)
