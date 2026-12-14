# Nap and Dream

If your assistant's memory is a kitchen noticeboard, a favorite recipe belongs there. The fifteenth “all clear” from a device probably doesn't. On a HomeSI with Memory Max, Nap is the free, local way to keep that board useful. Dream is Mem0's cloud service for doing deeper cleanup on the memories you keep with Mem0 online.

## What each one does

```text
ON YOUR HOMESI                         IN MEM0'S CLOUD
Nap (free local cleanup)               Dream (paid cloud consolidation)
  JSON rules catch repeat noise          Supersede: retire outdated facts
  Local cleanup checks other notes       Merge: combine duplicate memories
  Soft-expiry keeps the text             Synthesis: find patterns on a schedule
```

!!! info "What happens when Nap tidies up?"
    Nap is a lightweight cleanup pass. If you give it JSON rules, it checks saved notes against them before it spends model time on cleanup. A match can set aside the tenth “health check passed” without asking a model what it means. Nap also looks for duplicates and outdated notes. It **soft-expires** those memories so they're skipped in normal recall, without deleting the records or rewriting their text.

Dream compares what memories *mean*, not just which words they contain. **Supersede** can put an old recycling day in the past when a newer note corrects it, and **Merge** keeps one useful version of a repeated fact. Mem0 documents both as automatic on its hosted plans. Scheduled **Synthesis** is an opt-in on eligible paid plans; it can pull a pattern, like your preference for quick dinners on weeknights, from several separate notes. See the [Mem0 Dream guide](https://docs.mem0.ai/platform/features/dream) and [Mem0 pricing](https://mem0.ai/pricing).

## Choose what suits your household

**Nap and Dream are not mutually exclusive.** You can use Nap alone, Dream alone, or both:

- **Nap alone:** Keep the free default. The cleanup happens on your HomeSI, with no cloud subscription.
- **Dream alone:** If you pay for Dream and want it to do the consolidation, open **Memory Max → Manage…** and clear **Automatic local cleanup (Nap)**. Pausing Nap doesn't stop local memory from saving or recalling notes.
- **Both:** Keep Nap on and let Dream handle the heavier consolidation and scheduled Synthesis. If your box has the filter editor, save a tiny, specific Nap filter for the obvious noise. If you choose memories to share with Dream, sorting out routine chatter first means less cloud work to pay for. Nap doesn't upload memories to Mem0 or filter a separate cloud feed for you.

## Edit Nap's filter with your assistant

The filter editor comes with a HomeSI update. On a Memory Max box with its second drive ready, open **SI** in **Admin Mode**. If you don't see **Filter rules (JSON)** in the Nap panel, the copy-and-save workflow isn't available on your box yet.

1. In **Memory Max**, select **Manage…**.
2. Under Nap, select **Filter rules (JSON)**.
3. Click **Copy prompt for assistant**. It copies the instructions and your current filter rules.
4. Paste the prompt into ChatGPT or your local assistant. Describe what to catch or protect and ask for just the updated JSON.
5. Review the returned rules, then paste the JSON itself back into the filter box, without any surrounding explanation or code-fence markers.
6. Click **Save filter** and check the confirmation. Reopen **Filter rules (JSON)** to see the saved rules.

!!! tip "Start with one bit of noise you recognize"
    Try a narrow request such as “Ignore notes that say `status tick`, but keep anything marked `important preference`.” Use a local assistant if the rules include private details. Made-up examples work fine; you don't need to paste your actual memories or transcripts.

!!! example "Try it: four keys for a quieter notebook"
    ```json
    {
      "keep_patterns": ["important preference"],
      "drop_sources": ["transcript_backfill"],
      "drop_patterns": ["health check", "status tick"],
      "max_batch": 256
    }
    ```

    - **`keep_patterns`** protects notes from both drop rules. “Important preference: tell me if the boiler health check fails” stays in play even though it contains `health check`.
    - **`drop_sources`** matches a source or channel label exactly. Use `transcript_backfill` if you deliberately tagged an old transcript import with that label and want Nap to set aside its notes.
    - **`drop_patterns`** catches notes whose text contains a phrase such as `health check` or `status tick`. Like `keep_patterns`, it matches literal text without caring about uppercase or lowercase.
    - **`max_batch`** limits how many notes Nap can process in one pass if it hasn't judged them yet. `256` means up to 256 such notes per pass, not a limit on how many memories you can keep.

!!! note "For the assistant"
    The status-and-filter read and saved-filter update require the filter-editor update. Change settings or run a write pass only at the owner's request.

    - `GET /api/v1/local-ai/nap` reads Nap status and the saved `filter` (or `null`). Use it again after a settings change to confirm what was saved.
    - `PUT /api/v1/local-ai/nap` accepts `enabled` (boolean) and/or `filter` (the JSON object above or `null`); send at least one. A filter-only update does not turn automatic Nap on. Older releases accept `enabled` only.
    - `POST /api/v1/local-ai/nap` runs one pass. Set `dry_run: true` in the request payload to preview counts without changing memories, or `dry_run: false` to apply the pass. An optional `filter` in that payload is for this pass only.

## See also

- [How Hermes remembers](memory.md)
- [Local AI models](local-models.md)
