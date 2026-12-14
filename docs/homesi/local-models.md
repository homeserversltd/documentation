# Local AI models

Your HomeSI can keep AI models close to home, ready to help without sending a local model's work to a cloud provider. Think of the model shelf as a bookcase and the slots as the books you have open for different jobs.

```text
  Model shelf ──► BRAIN   conversation and reasoning
              ├─► EAR     speech to text
              ├─► EMBED   finding related meaning
              └─► RERANK  ordering relevant results
```

## Explore your model shelf

1. On your HomeSI screen, choose **Enter Admin Mode** and unlock it with your PIN.
2. Open the **SI** tab. Look at **Model shelf** for available models and **On card** for the models currently in slots.
3. Choose a suitable model on the shelf to see its details, then use **Slot in**. The screen shows the model's role and available settings.
4. Check **On card** and **GPU activity & VRAM** to see what's loaded and how your graphics card is doing. A model needs enough available graphics memory to fit.

!!! info "Four jobs, four slots"
    The brain handles text, the ear turns speech into text, the embed slot helps find things by meaning, and the rerank slot helps put results in a useful order. They are separate jobs, so changing one slot doesn't mean every other slot has to use the same model.

## Choose your assistant's brain

In the **SI** tab, find **Assistant model** and choose **Change model…**. Load a model into **BRAIN** first, then turn on **Use local model from BRAIN slot**. The dialog shows which model your assistant is using and offers to restart the assistant after the change. You can switch back to your saved cloud provider from the same dialog when available; switching is manual, not an automatic fallback.

!!! tip "Local or cloud?"
    A local model runs on your HomeSI. A cloud provider is a separate choice, so check **Assistant model** when you want to know which one is currently in use. If a slot or the graphics card is unavailable, the screen will tell you instead of showing an invented reading.

!!! note "For the assistant"
    Read `local-ai/card`, `local-ai/library`, `local-ai/memory`, `local-ai/edition`, `local-ai/nap`, `local-ai/query`, and `local-ai/runtime/status`. Slots: `local-ai/slot/brain`, `local-ai/slot/ear`, `local-ai/slot/embed`, `local-ai/slot/rerank`. Read the assistant's choice with `hermes/model/read-hermes-local-brain`; change it only at the owner's request with `hermes/model/set-hermes-local-brain`. Check the result and runtime status; do not evict a loaded model without the owner's permission.

## See also

- [Ask Hermes for a hand](ask-hermes.md)
- [How Hermes remembers](memory.md)
- [Edit Hermes configuration](hermes-config.md)
