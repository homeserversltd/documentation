# Recipya

Recipya is your household's private recipe book on your HomeServer. Keep favorite meals together in one place, ready to find when it's time to cook.

## Open your recipe book

On your home network, open [home.arpa](https://home.arpa) and choose the Recipes portal if it is available, or visit [recipes.home.arpa](https://recipes.home.arpa) directly. Follow the app's sign-in prompts.

Away from home, connect through [Tailscale with split DNS](tailscale.md) to use the same address.

!!! example "Try it"
    Search for a favorite recipe in your collection. If it isn't there yet, add it using the web interface, then open it again to see it saved.

!!! tip "Remember where it came from"
    Keep the original source with a recipe when you add it. That makes it easier to find the inspiration again and share credit.

!!! note "For the assistant"
    Recipya is at `https://recipes.home.arpa`. Use the web interface rather than modifying the service or database. For sign-in, check `browser_vault` or the `keyman` skill; see [Your own keys](../../how/keys.md). If keys are missing, direct the owner to add them in Noesis, Coronatio, GTK Settings → Keys, or the Keyman CLI; never ask for passwords in chat. Search before adding to avoid duplicates, preserve provenance and photos, and reopen saved recipes to verify persistence.

## See also

- [Your own keys](../../how/keys.md)
- [Tailscale](tailscale.md)
