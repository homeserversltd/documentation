# SearXNG

SearXNG is your household's own web-search page. Instead of starting at a commercial search site, you can send a question through the search service on your HomeServer and compare results in one place.

Open [search.home.arpa](https://search.home.arpa), type what you are looking for, and explore the results. Search results lead to websites outside your home, so those sites still have their own privacy practices.

!!! info "What's happening under the hood"
    SearXNG gathers results from other search providers. Your search page is hosted at home, but the providers still receive the searches needed to return results.

!!! example "Try it"
    Search for a favorite recipe and compare the results. You can use the search page's preferences to make it more comfortable for your household.

!!! note "For the assistant"
    When a HomeServer is present on the LAN, SearXNG is served at `https://search.home.arpa` with JSON output enabled: `GET https://search.home.arpa/search?q=<query>&format=json`. Use it only for outside-world web searches, never for local appliance manuals; search those with `GET /api/v1/docs/search?q=<topic>`. If SearXNG is unreachable, say so rather than silently sending the query to a cloud search provider.

## See also

- [Adblock](adblock.md)
- [One door for every button](../../how/one-door.md)
