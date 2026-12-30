# Automated build helper (Woodpecker)

Pairing HomeSI as a build helper is **optional**. Your HomeServer builds custom tabs on its own out of the box. Follow this guide only if you want HomeSI to take on builds. Its build helper, called a Woodpecker agent, stays idle until you save an agent token from your HomeServer.

!!! warning "Only run builds you trust"
    The build helper runs commands directly on your HomeSI as the `woodpecker-agent` user, without a container to isolate them. Only activate repositories and run changes you trust, including changes to the build instructions.

When your HomeSI starts on the network run by your HomeServer, it automatically trusts your HomeServer's **House Certificate** the first time. If you first started HomeSI on its own, connect it to your HomeServer's network and restart HomeSI.

If you later replace your HomeServer's household **root** certificate, choose **Enter Admin Mode**, then go to **Admin → Updates → Renew household trust** on HomeSI. Approve only if you expected your HomeServer's root certificate to change.

1. **Make a token on your HomeServer.** Open [Woodpecker](https://ci.home.arpa) and sign in through Forgejo as `owner`. Use the **HomeServer's Appliance Skeleton Key** from the sticker on your HomeServer, or the Forgejo password you chose if you changed it.

    Go to **Admin Settings → Agents → Add agent** and give this agent a name you’ll recognize. Create it and copy the new agent token when Woodpecker shows it. This token is separate from your HomeServer's Forgejo access token. Keep it out of chat and out of your repositories.

2. **Save the token on your HomeSI.** Choose **Enter Admin Mode**, then go to **Admin → System → Secrets & Access → Your Keys → Woodpecker agent token**. Paste the token into **New Key Value** and **Verify New Key Value**, then press **Save**. HomeSI stores it securely and starts `woodpecker-agent.service`. The helper connects to `ci.home.arpa:9443` over TLS. You don’t need to open a terminal or edit any files.

3. **Check that your HomeSI has checked in.** Back in [Woodpecker](https://ci.home.arpa), open **Admin Settings → Agents** and look for a recent **Last contact** on the agent you named. Open **Edit agent** and look under **Custom Labels** for `!household=homesi`. The `!` means the helper only takes workflows labeled `household: homesi`.

For a project to build, see [Your own tab](../services/your-own-tab.md) and add the `household: homesi` label to its `.woodpecker.yml`:

```yaml
labels:
  household: homesi
```

To learn more about where you enter secrets on HomeSI, see [Secrets and your vault](secrets-and-vault.md).

!!! note "For the assistant"
    Use HomeSI's local Caduceus base URL `http://127.0.0.1:8787`:

    - `GET http://127.0.0.1:8787/api/v1/woodpecker/agent` reports `token_present` and `unit_active`. An active local service does not prove registration; check **Last contact** in Woodpecker.
    - `POST http://127.0.0.1:8787/api/v1/woodpecker/agent-token` is write-only. Have the owner enter the token directly on HomeSI. Never ask for it in chat, print it, log it, or echo it.

    To run a tab's workflow on a paired HomeSI build helper, follow [Your own tab](../services/your-own-tab.md) and add `labels: { household: homesi }` at the top level of `.woodpecker.yml`.
