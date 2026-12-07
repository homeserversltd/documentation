# How Hermes remembers

Your HomeSI can remember your preferences, ongoing projects, and corrections from one conversation to the next without sending a single word to the cloud. Think of it like a notebook on your desk: your full conversation history stays archived safely on disk, while a smaller, searchable notebook holds the distilled facts Hermes reaches for when you talk.

## How Mem0 and Nap work together

On a HomeSI with Memory Edition enabled, two quiet local pieces keep that notebook useful:

- **Mem0** runs inside Hermes against a local Qdrant vector database on your dedicated memory drive. At the start of each turn, Hermes looks up relevant memories; after each turn, your local model extracts new facts and adds them to the store.
- **Nap** wakes up automatically whenever new memories land. It compares fresh notes against older ones, and when a new note repeats or replaces an older one, Nap marks the older note as `folded` or `stale` and sets its expiration date to yesterday.

!!! info "What's happening under the hood"
    Nap never deletes a memory or rewrites your words. Setting Mem0's built-in expiration date hides older duplicates and outdated facts from normal recall (`show_expired=False` by default), while keeping every record intact and reversible if you ever want to look back.

If you prefer Mem0's hosted cloud consolidation (Dream), you can opt in through your Hermes dashboard at any time; local-only memory stays the default.

## What to expect with a large backlog of logs or transcripts

Mem0 is built to digest normal conversations a turn at a time. If you suddenly feed it tens of thousands of historical chat transcripts or automated logs in one blast, three things happen in practice:

1. **Automated chatter crowds out real preferences.** Status ticks, routine scripts, and repetitive tool logs look like facts to a small local extractor, quickly filling the index with noise.
2. **Consolidation slows down.** Each Nap pass has a 180-second window. Asking Nap to judge tens of thousands of brand-new memories in a single uncapped wake can time out before it finishes.
3. **Recall gets muddy.** When half the store is old status chatter, useful everyday facts have to compete for the top search slots.

!!! tip "How to import old transcripts cleanly"
    - **Work from a copy:** Never edit or delete your original conversation transcripts.
    - **Skip automated noise first:** Drop health checks, cron logs, and repetitive status runs before feeding text to Mem0.
    - **Summarize long threads:** Group 10–20 related turns into a short episode summary instead of replaying every individual message.
    - **Tag imported batches:** Attach a metadata tag such as `{"source": "transcript_backfill"}` when calling Mem0's `add()` so you can filter or hide an import later without touching live memories.
    - **Pace the import and cap Nap:** Feed batches steadily and set `max_batch` on Nap so every wake finishes quickly.

## Filtering noise and capping Nap passes

When you want Nap to sweep repetitive patterns out of recall automatically — or keep every wake fast during a big import — you can pass an optional `filter` object to `POST /api/v1/local-ai/nap`:

```json
{
  "dry_run": true,
  "filter": {
    "drop_patterns": ["health check", "status tick"],
    "drop_sources": ["transcript_backfill"],
    "keep_patterns": ["important preference"],
    "max_batch": 256
  }
}
```

- **`keep_patterns`** wins first: any memory containing one of these phrases (case-insensitive) is kept even if it matches a drop rule.
- **`drop_sources`** matches `metadata.source` or `metadata.channel` exactly.
- **`drop_patterns`** matches case-insensitive substrings in the memory text.
- **`max_batch`** caps how many unjudged memories one Nap wake inspects, keeping each pass well inside the 180-second window.

Matched memories are softly expired (`nap_state: "filtered"`) *before* Nap runs similarity search or local-model judgment, so noisy entries burn zero model time. Omitting `filter` (or setting it to `null`) runs Nap's default uncapped pass with no filtering.

!!! warning "Preview with `dry_run: true` first"
    Run a dry-run pass before turning a new filter loose on your live store. A dry run writes nothing and lists every proposed `filtered`, `folded`, and `stale` mark in its reply.

!!! note "For the assistant"
    - Inspect Nap on a HomeSI through `POST /api/v1/local-ai/nap` (no admin PIN required; `exousia: false`).
    - Pass `{"dry_run": true, "filter": {...}}` to preview `filtered`, `judged`, `folded`, `stale`, and `gist` counts without mutating Qdrant.
    - Omitted or `null` `filter` selects primitive Nap behavior (`filtered: 0`, no batch cap). Unknown keys inside `filter` are skipped safely.
    - Never delete or edit raw session transcripts; Nap soft-expires memories via Mem0's native `expiration_date` only.
