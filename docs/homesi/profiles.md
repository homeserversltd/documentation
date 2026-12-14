# Separate Hermes profiles for your household

One HomeSI can run more than one Hermes assistant at the same time. Each profile keeps its own personality, chat history, Matrix room, and Mem0 memory collection — so one person's recipes, shopping lists, and childcare notes stay completely separate from another person's work, without needing a second box or a second database service.

```text
Agora room (main)      ──► @hermes:home.arpa        ──► profile: default    (Mem0: mem0)
Agora room (household) ──► @household-bot:home.arpa ──► profile: household  (Mem0: mem0_household)
                                                        ▲
                                  one hermes-gateway.service (multiplex_profiles: true)
                                  one local Qdrant vector store (127.0.0.1:6333)
```

## 1. Create the new profile

Sign in to your HomeSI as the `hermes` user and create a named profile (for example, `household`):

```bash
hermes profile create household --description "Household recipes, childcare, lists, and family notes."
```

This creates `~/.hermes/profiles/household/` with its own `config.yaml`, `.env`, `SOUL.md`, `sessions/`, and `state.db`. Provider sign-ins saved in `~/.hermes/auth.json` are shared automatically unless you pass `--isolated-auth`.

## 2. Give it a clear role and workspace

Edit `~/.hermes/profiles/household/SOUL.md` so the profile knows what it handles (such as recipes, meal plans, childcare routines, and lists) and what it should stay out of.

In `~/.hermes/profiles/household/config.yaml`, point `terminal.cwd` at a dedicated folder and disable toolsets the profile does not need:

```yaml
agent:
  disabled_toolsets:
    - kanban
    - code_execution
terminal:
  backend: local
  cwd: /home/hermes/.hermes/profiles/household/workspace/household
```

## 3. Isolate Mem0 memory on the same Qdrant store

If your HomeSI runs **Memory Max**, you do not need a second Qdrant daemon. Copy the native Mem0 plugin into the new profile and give it its own `mem0.json` with a distinct `user_id`, `agent_id`, and `collection_name`:

```bash
cp -a ~/.hermes/plugins/mem0 ~/.hermes/profiles/household/plugins/mem0
```

Create `~/.hermes/profiles/household/mem0.json` (`chmod 600`):

```json
{
  "mode": "oss",
  "user_id": "household",
  "agent_id": "household",
  "oss": {
    "llm": {
      "provider": "openai",
      "config": {
        "model": "brain",
        "openai_base_url": "http://127.0.0.1:8100/v1",
        "api_key": "local-no-auth",
        "is_reasoning_model": false
      }
    },
    "embedder": {
      "provider": "openai",
      "config": {
        "model": "embed",
        "openai_base_url": "http://127.0.0.1:8101/v1",
        "api_key": "local-no-auth",
        "embedding_dims": 768
      }
    },
    "vector_store": {
      "provider": "qdrant",
      "config": {
        "url": "http://127.0.0.1:6333",
        "embedding_model_dims": 768,
        "collection_name": "mem0_household"
      }
    }
  }
}
```

Then enable `mem0` in `~/.hermes/profiles/household/config.yaml`:

```yaml
memory:
  memory_enabled: true
  provider: mem0
plugins:
  enabled:
    - mem0
```

!!! info "Separate recall, shared daemon"
    Giving the new profile its own `collection_name` and `user_id` keeps its saved facts completely separate from your `default` profile's `mem0` collection. Automatic **Nap** cleanup watches only the `default` profile's `mem0` collection, so it will not interfere with the secondary profile.

## 4. Connect a discrete Matrix bot and private room

Each profile needs its own Matrix bot account, separate from every human login.

!!! warning "Keep human logins and bot accounts separate"
    Do not reuse a family member's Matrix username as the bot's `MATRIX_USER_ID`. Hermes ignores messages sent by its own Matrix account to avoid reply loops. Create one account for the person (for example `@alex:home.arpa`) and a separate account for the bot (for example `@household-bot:home.arpa`).

1. Open [Agora](https://agora.home.arpa) on your HomeServer and create a dedicated bot account (such as `@household-bot:home.arpa`).
2. While signed in as the bot in Agora (Cinny), open **Settings → About** (or **Settings → Account**) and copy the **Access Token**. Keep that session signed in (signing out can invalidate the token).
3. Create a private room (for example **Household**), invite the family members who should use it, and invite the bot account. Copy the room's internal ID (for example `!roomid:home.arpa` from **Room settings → Advanced**).
4. Add the bot's credentials to `~/.hermes/profiles/household/.env` (`chmod 600`):

```bash
MATRIX_HOMESERVER=https://matrix.home.arpa
MATRIX_USER_ID=@household-bot:home.arpa
MATRIX_ACCESS_TOKEN=<paste-bot-token-here>
MATRIX_ALLOWED_USERS=@owner:home.arpa,@partner:home.arpa
MATRIX_HOME_ROOM=!roomid:home.arpa
MATRIX_FREE_RESPONSE_ROOMS=!roomid:home.arpa
MATRIX_REQUIRE_MENTION=false
MATRIX_AUTO_THREAD=false
```

5. Mirror the non-secret room settings in `~/.hermes/profiles/household/config.yaml`:

```yaml
matrix:
  require_mention: false
  free_response_rooms: "!roomid:home.arpa"
  allowed_rooms: "!roomid:home.arpa"
  auto_thread: false
platforms:
  matrix:
    enabled: true
    home_channel:
      platform: matrix
      chat_id: "!roomid:home.arpa"
      name: Household
      user_id: "@owner:home.arpa"
      scope_id: home.arpa
```

6. Make sure `gateway.multiplex_profiles: true` is set in your `default` profile's `~/.hermes/config.yaml` so one gateway service runs every profile together.

## 5. Optional: dedicated private Git repository on Forgejo

If you want the profile to save markdown recipes, lists, and notes in Git without being able to push to any other repository on your HomeServer's Forgejo (`https://git.home.arpa`):

1. Create a private repository in Forgejo (for example `owner/household`).
2. Create a separate non-admin Forgejo user (for example `household-bot`), add it as a **Write** collaborator on that repository only, and generate a personal access token scoped to `write:repository`.
3. Store that credential in `~/.hermes/profiles/household/.git-credentials` (`chmod 600`) and point the workspace clone's local `.git/config` at it so any system credential helper is cleared first:

```bash
git config --local --unset-all credential.helper || true
git config --local --add credential.helper ""
git config --local --add credential.helper "store --file=/home/hermes/.hermes/profiles/household/.git-credentials"
```

## 6. Restart the gateway and verify

Restart the user gateway service and confirm every profile is online:

```bash
systemctl --user restart hermes-gateway.service
hermes profile list
```

Check `~/.hermes/gateway_state.json` to confirm `served_profiles` includes your new profile and `<profile>:matrix` shows `"state": "connected"`. Send a test message in the new Matrix room — your household assistant should reply right away without needing an `@mention`.

!!! note "For the assistant"
    Never ask the owner to paste a Matrix access token, Forgejo token, or account password into chat, and never commit `.env` or `.git-credentials` to Git. Keep secrets in `0600` files inside `~/.hermes/profiles/<name>/`.

    - Verify profile status with `hermes profile list` and `~/.hermes/gateway_state.json`.
    - Verify Mem0 isolation by checking `GET http://127.0.0.1:6333/collections` for the separate `collection_name`.

## See also

- [Connect Hermes to Matrix](matrix.md)
- [How Hermes remembers](memory.md)
- [Edit Hermes configuration](hermes-config.md)
- [Secrets and your vault](secrets-and-vault.md)
