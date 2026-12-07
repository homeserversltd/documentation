# How Hermes remembers

Your HomeSI can remember your preferences, ongoing projects, and corrections from one conversation to the next without sending a single word to the cloud. Think of it like a notebook on your desk: your full conversation history stays archived safely on disk, while a smaller, searchable notebook holds the distilled facts Hermes reaches for when you talk.

## How Mem0 and Nap work together

On a HomeSI with Memory Edition enabled, two quiet local pieces keep that notebook useful:

- **Mem0** runs inside Hermes against a local Qdrant vector database on your dedicated memory drive. At the start of each turn, Hermes looks up relevant memories; after each turn, your local model extracts new facts and adds them to the store.
- **Nap** wakes up automatically whenever new memories land. It compares fresh notes against older ones, and when a new note repeats or replaces an older one, Nap marks the older note as `folded` or `stale` and sets its expiration date to yesterday.

!!! info "What's happening under the hood"
    Nap never deletes a memory or rewrites your words. Setting Mem0's built-in expiration date hides older duplicates and outdated facts from normal recall (`show_expired=False` by default), while keeping every record intact and reversible if you ever want to look back.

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

## How Nap filtering works and where it lives

There is no separate filter file to hunt for on disk. Your filter rules live right inside the `nap` routine's payload on Caduceus (or in a one-off `POST /api/v1/local-ai/nap` call). Whenever Qdrant records new memories, Caduceus wakes Nap and hands it that exact JSON `filter` object:

```json
{
  "dry_run": true,
  "filter": {
    "keep_patterns": ["important preference", "project notes"],
    "drop_sources": ["transcript_backfill"],
    "drop_patterns": ["health check", "status tick"],
    "max_batch": 256
  }
}
```

- **`keep_patterns`** wins first: any memory containing one of these phrases (case-insensitive) is kept even if it also matches a drop rule.
- **`drop_sources`** matches `metadata.source` or `metadata.channel` exactly.
- **`drop_patterns`** matches case-insensitive substrings in the memory text.
- **`max_batch`** caps how many unjudged memories one Nap wake inspects, keeping each pass well inside the 180-second window.

Matched memories are softly expired (`nap_state: "filtered"`) *before* Nap runs similarity search or local-model judgment, so noisy entries burn zero model time. Omitting `filter` (or setting it to `null`) runs Nap's default uncapped pass with no filtering.

### Maintaining your filter and our recommendations for Nap

- **Always preview with `dry_run: true` first.** A dry run writes nothing and returns every proposed `filtered`, `folded`, and `stale` mark so you can confirm your rules match only what you want hidden.
- **Pair `drop_patterns` with `keep_patterns`.** Protect the topics you care about most in `keep_patterns` so a broad drop phrase never hides a real memory.
- **Set `max_batch` (such as `256`) whenever you import logs.** That keeps every automatic wake short and predictable while Nap works through a backlog in calm bites.
- **Keep your filter active on the `nap` routine.** Once a dry run looks right, ask Hermes to save the filter onto the registered `nap` routine so every future wake keeps your notebook tidy automatically.

## Turning Nap off (and back on)

You can pause Nap at any time — for example, while staging a big import or if you switch to Mem0's hosted Dream service — without turning off Mem0 itself. Hermes keeps remembering and recalling; only the local consolidation pass pauses. Ask Hermes to disable the `nap` routine, or re-enable it whenever you want local consolidation running again.

## Free local Nap vs. paid Mem0 Dream

HomeSI Memory Edition gives you two clear choices, and local-only is always the default:

- **Nap (free, built in, 100% local):** Included with your HomeSI at no extra cost. Nap is a simple, lightweight local consolidation pass — it uses your box's own local model, metadata flags, and Mem0's native expiration dates to hide duplicates, contradictions, and filtered noise without sending anything off your network.
- **Mem0 Dream (paid, hosted by Mem0):** If you want heavier frontier-model consolidation, synthesis, and hosted retrieval filtering, Mem0 offers **Dream** as a paid cloud service through the Mem0 providers (`app.mem0.ai`). Because Dream is hosted by Mem0, you pay Mem0 directly for a Platform API key and configure Hermes to use Platform mode (`hermes memory setup`).

!!! tip "Switching to paid Mem0 Dream"
    If you opt in to Mem0's paid Platform and Dream service, **turn Nap off** on your HomeSI so local consolidation and hosted Dream do not overlap. Your HomeSI never sends memories to Mem0's cloud unless you explicitly set up a Mem0 Platform API key.

!!! note "For the assistant"
    - **Preview a filter (no writes):** `POST /api/v1/local-ai/nap` with `{"dry_run": true, "filter": {...}}` (`exousia: false`, no PIN required). Read `filtered`, `judged`, `folded`, `stale`, `gist`, and `marks[]`.
    - **Persist a filter on the automatic `nap` routine:** `POST /api/v1/appliance/caduceus-pid2-routines/enable-one-routine-registration-from-its-envelope` with the `caduceus.pid2.routine.v1` envelope for `routine_id: "nap"` carrying `"payload": {"filter": {...}}` and `"keep": ["ok", "judged", "folded", "stale", "filtered", "gist", "firstMissingSignal"]`.
    - **Turn Nap off:** `POST /api/v1/appliance/caduceus-pid2-routines/disable-one-routine-by-its-routine-id` with `{"id": "nap"}`.
    - **Turn Nap back on:** re-send the `enable-one-routine-registration-from-its-envelope` call above.
    - **Primitive behavior:** omitting `filter` or setting it to `null` runs uncapped default Nap (`filtered: 0`). Unknown keys inside `filter` are skipped safely.
    - **Paid Dream opt-in:** help the owner configure Mem0 Platform mode only when they explicitly ask to connect their own `app.mem0.ai` account, never embed API keys in docs or logs, and disable the local `nap` routine when switching to hosted Dream.
    - **Sacred transcripts:** never delete or edit raw session transcripts; Nap soft-expires memories via Mem0's native `expiration_date` only.
