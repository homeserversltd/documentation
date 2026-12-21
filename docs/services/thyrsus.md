# Thyrsus: commit with your assistant

!!! note "For the assistant"
    1. Run `sudo /usr/local/sbin/agathodaimon/cli.py thyrsus propose <repo path> -m "<what changed>"`.
    2. If `ok` is not true, stop with `firstMissingSignal`.
    3. Show the human `pr_url` when `ok` is true.
    4. Wait for the human to review the proposal in Forgejo.
    5. Use `admit` below only if the human explicitly says this turn to merge this proposal.

    Replace `<repo path>` with the repository's local path on the device where the assistant runs, and `<what changed>` with a short description. On HomeSI, the token saved in the website field is encrypted in the Keyman vault, never in a plaintext file. HTTP never returns it; local tools hold it briefly in memory only when needed and clear the temporary exchange.

    Check the connection with `sudo /usr/local/sbin/agathodaimon/cli.py thyrsus forge`. Read `forge`, `token_present`, and `reachable`; the forge is always `git.home.arpa`.

    Only when the human explicitly instructs you this turn to merge this proposal, run `sudo /usr/local/sbin/agathodaimon/cli.py thyrsus admit <repo path> <pr number>`. Read `ok` and `merged_sha`.

    For Caduceus HTTP calls, `POST /api/v1/thyrsus/propose` takes `repo` and `message`; read `ok`, `pr_url`, and `firstMissingSignal`. With the same explicit instruction to merge this proposal this turn, `POST /api/v1/thyrsus/admit` takes `repo` and `pr`; read `ok` and `merged_sha`.

## For you

Thyrsus lets your assistant commit changes and open a proposal for you to review.
You decide what gets merged. The proposal includes all changes in the repository.

Your starter repository lives on your HomeServer's Forgejo at
[git.home.arpa](https://git.home.arpa). HomeSI uses that same Forgejo, never its own.
On HomeSI, make a token in your HomeServer's Forgejo under **Settings → Applications**.
Paste it into the HomeSI website field **Your HomeServer's Forgejo token**, not into
chat. Saving it keeps it encrypted in the box's vault, never in a plaintext file.
Your assistant can check the connection without showing the token.

Open the `pr_url` your assistant shows you. Review the changes, read diffs, add
comments, or close the proposal on that Forgejo web page. You can merge it there.

Your assistant may merge the proposal only when you explicitly ask it to merge that
proposal in your current conversation. A successful proposal is not permission to merge.

## See also

- [Your own tab](your-own-tab.md)
- [One door for every button](../how/one-door.md)
