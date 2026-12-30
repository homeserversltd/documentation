# Local AI models

Your HomeSI can keep AI models close to home, ready to help without sending a local model's work to a cloud provider. Think of the model shelf as a bookcase and the slots as the books you have open for different jobs.

```text
  Model shelf ──► Text-to-Text   conversation and reasoning
              ├─► Voice-to-Text  speech to text
              ├─► Search         finding related meaning
              └─► Ranking        ordering relevant results
```

## Explore your model shelf

1. On your HomeSI screen, choose **Enter Admin Mode** and unlock it with your PIN.
2. Open the **SI** tab. Look at **Model shelf** for models already on your HomeSI and **Loaded in Memory** for the ones in use.
3. Choose a model from the shelf. Select **Load** if its slot is empty or **Swap in** if you're replacing a loaded model.
4. Check **Loaded in Memory** and **GPU activity & VRAM** to see what's loaded and how much room you have. A model needs enough free graphics memory to fit.

!!! info "Different models for different jobs"
    **Text-to-Text** handles chat and writing. **Voice-to-Text** turns speech into words. **Search** finds related material, and **Ranking** puts the most useful results first. You can change one slot without changing the others.

## Choose where Hermes thinks

Load a **Text-to-Text** model first. In the **SI** tab, open **Hermes Assistant → Settings…** and turn on **Think with the model on this HomeSI**. The dialog offers to restart Hermes after the switch. Turn the same setting off to use your saved cloud provider and model, if you've set one up. Hermes never switches on its own.

!!! tip "Local or cloud?"
    Check **Thinks with** on the **Hermes Assistant** card to see what Hermes is using now.

## Picking a model for chat vs. building tabs

The included starter model is a good fit for offline chat, notes, and quick tweaks. If you're asking Hermes to build a custom Rust tab from scratch, a stronger coding model can get you to a working build sooner, with fewer rounds of fixes.

For offline work, try a larger coding model on your **Model shelf** that fits your HomeSI. If you'd rather use the cloud, [connect a provider in the Hermes Dashboard and pick a coding model](sign-in.md#connect-nous-portal-or-another-ai-provider), then turn off **Think with the model on this HomeSI**. With a cloud model, Hermes sends the model's work to that provider.

!!! note "For the assistant"
    - Read with `GET /api/v1/local-ai/card`, `GET /api/v1/local-ai/library`, `GET /api/v1/local-ai/memory`, or `GET /api/v1/local-ai/nap`. Check the runtime with `caduceus local-ai runtime status` (CLI only).
    - Change the edition or a slot only at the owner's request: `PUT /api/v1/local-ai/edition`, `PUT /api/v1/local-ai/slot/brain`, `PUT /api/v1/local-ai/slot/ear`, `PUT /api/v1/local-ai/slot/embed`, or `PUT /api/v1/local-ai/slot/rerank`.
    - Read Hermes’s local model choice with `POST /api/v1/hermes/model/read-hermes-local-brain`; change it at the owner's request with `POST /api/v1/hermes/model/set-hermes-local-brain`. Check the result and runtime status. Do not evict a loaded model without permission.

## See also

- [Ask Hermes for a hand](ask-hermes.md)
- [How Hermes remembers](memory.md)
- [Edit Hermes configuration](hermes-config.md)
