# How Hermes remembers

Your HomeSI can remember your preferences, ongoing projects, and corrections from one conversation to the next without sending a single word to the cloud. Think of it like a notebook on your desk: your full conversation history stays archived safely on disk, while a smaller, searchable notebook holds the distilled facts Hermes reaches for when you talk.

## How Mem0 and Nap work together

On a HomeSI with Memory Max, two quiet local pieces keep that notebook useful:

- **Mem0** runs inside Hermes and keeps the searchable notebook on your dedicated memory drive. At the start of each turn, Hermes looks up relevant memories; after each turn, your local model extracts new facts and adds them to the store.
- **Nap** wakes up when new memories land if automatic cleanup is on. It compares fresh notes against older ones, and when a new note repeats or replaces an older one, Nap marks the older note as `folded` or `stale` and sets its expiration date to yesterday.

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
    - **Pace the import and cap Nap:** Feed batches steadily. If your box has the Nap filter editor, use `max_batch` to limit how much Nap takes on in one pass.

## How Nap filtering works and where it lives

Nap can set aside notes that match a repetitive phrase or an import label before it asks the local model to look at them. See [Nap and Dream](nap-and-dream.md#edit-naps-filter-with-your-assistant) for the rules and where to edit them.

## Turning Nap off (and back on)

In **Memory Max → Manage…**, clear **Automatic local cleanup (Nap)** to pause automatic passes, or check it again to resume them. Hermes can still save and recall local memories while Nap is paused.

## Free local Nap vs. paid Mem0 Dream

**Nap** is the free, local default with Memory Max, while **Dream** is Mem0's optional cloud consolidation service. They're not mutually exclusive: if you pay for Dream, you can pause automatic Nap and use Dream alone, or keep automatic Nap on with a small filter if your box has the filter editor. See [Nap and Dream](nap-and-dream.md) for the full comparison and the copy-and-paste JSON filter guide.

!!! note "For the assistant"
    Preview filter changes with a dry run before applying them; see [Nap and Dream](nap-and-dream.md) for the exact calls. Never delete or edit raw session transcripts.

## See also

- [Nap and Dream](nap-and-dream.md)
- [Local AI models](local-models.md)
- [Ask Hermes for a hand](ask-hermes.md)
