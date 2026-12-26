# Task board (Kanban)

Your task board holds cards for jobs your assistant can take on. **HomeSI Orchestrator** works like a front desk: it checks that the job is clear, then hands it to your main assistant. **Hermes Built-in** lets a team of specialist assistants pick up work and hand it to each other. Choose **Off** if you’d rather move cards and start work yourself.

| | HomeSI Orchestrator | Hermes Built-in | Off |
| --- | --- | --- | --- |
| Big idea | One main assistant, with a separate card checker. | A team of specialists that can hand work to each other. | You run the board yourself. |
| When it wakes up | Responds to board changes or a job timing out. No regular polling. | Checks all active boards every 60 seconds by default. | Never checks for work on its own. |
| Before work starts | Checks new or unclear cards and fills in what it can. | Sends ready cards straight to the assigned specialist, without a separate check. | You decide when a card is ready. |
| Who does the work | Your main assistant. | The specialist profile assigned to the card. | You start the work when you want it done. |
| Your card list | Keeps your cards intact and starts eligible follow-ups once the work they depend on is done. | Specialists can create and link cards for each other. | The cards stay where you put them. |
| Stuck or blocked work | Frees up work that times out so it can be picked up again. Blocked cards wait for you to unblock them. | Can block a card after repeated failures to start its worker. | You decide whether to retry or unblock a card. |
| Pick this if… | You want one assistant and help getting cards ready. | You want different assistants to handle different parts of a job. | You want nothing to start unless you ask. |

## What happens when you add a card?

### HomeSI Orchestrator

This is the default on a new HomeSI. Say you add a card called “Sort the holiday photos.” A separate card checker can fill in details it can establish and hold the card if something is still unclear. Once the card is ready, your main assistant does the work. The checker works on your original card rather than splitting it into smaller tasks. If you’ve already linked a follow-up card, it can become ready once the work it depends on is finished.

!!! tip "Give the checker a clear starting point"
    Say what you want, what’s in or out of bounds, what still needs answering, and how you’ll know the job is done. For example: “Find duplicates in the July photo folder. Leave the originals alone and give me a list to review before anything is deleted.”

### Hermes Built-in

Mark the card ready and assign it to the specialist you want. On its next scheduled check, Hermes can send the card straight to that specialist without looking it over first. Each specialist profile has its own memory and can work in a separate workspace. For example, one assistant could make a list of likely duplicate photos, then create and link a review card for a second assistant.

### Off

Adding a card puts it on the board, but neither automatic manager picks it up. You can still use the board as a list, move cards yourself, or start work manually when you’re ready.

## Switch modes on your HomeSI

1. Open **Admin Mode**, then go to the **SI** tab.
2. In the **Assistant** card, click **Settings…**.
3. Under **Task board**, choose **HomeSI Orchestrator**, **Hermes Built-in**, or **Off**.
4. Enter your PIN if prompted. Your selection starts saving right away. When you switch between the two automatic modes, HomeSI turns the previous one off before turning the new one on. Check the displayed status to confirm your choice.

If the status says the settings disagree, open **Settings…** and pick your preferred mode again. Check that the status now shows the mode you picked.

## See also

- [Ask Hermes for a hand](ask-hermes.md)
- [Edit Hermes configuration](hermes-config.md)

!!! note "For the assistant"
    Use the PIN-gated `POST /api/v1/hermes/kanban/manager` with `{}` to read the current `position`. Switch only at the owner’s request: send `{"position": "ours"}` for HomeSI Orchestrator, `{"position": "theirs"}` for Hermes Built-in, or `{"position": "none"}` for Off. Confirm the resulting `position` in the final `after` stage. If it is `mixed`, report the disagreement.
