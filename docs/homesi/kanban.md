# Task board (Kanban)

The makers of Hermes and the maker of HomeSI have two different visions for a Kanban task board. Hermes takes a serious, advanced approach: a team of specialist agents can share the work. HomeSI takes a simple, straightforward approach: one worker handles the tasks, with a gatekeeper helping keep each card clear. Your box lets you choose either approach, or turn automatic management off entirely.

```text
                         HomeSI Orchestrator             Hermes Built-in
Trigger                  Board changes and deadlines     Gateway tick, normally 60 seconds
Profiles                 One default worker;             Multiple named specialists
                         orchestrator checks cards
Card discipline          Clear Four-D brief;             Multi-role pipelines, tenants,
                         keep the same cards             and separate workspaces
Best fit                 A straightforward task list     A collaborating specialist team
```

## Choose what suits your household

- **HomeSI Orchestrator** is the default when your HomeSI is born. It listens for board activity instead of polling on a timer, and uses your `default` Hermes profile for worker execution. A separate `orchestrator` profile helps prepare and check cards rather than doing the work itself.
- **Hermes Built-in** is the upstream Hermes manager. It sweeps all boards on a periodic gateway tick, normally every 60 seconds, and can route work to named specialist profiles with their own persistent memories. It supports soft tenant namespaces, task workspaces, and `kanban_*` tools for coordination. Repeated worker spawn failures can automatically block a card.
- **Off** turns both automatic managers off. Your cards stay on the board for you to manage manually.

!!! info "A clear card is easier to work on"
    The HomeSI Orchestrator checks a card's Four-D brief: its destination, definition, doubt or proof, and what done looks like. It is instructed to keep the same cards rather than splitting them behind your back. The manager can reclaim timed-out runs and release eligible child cards after their parents finish. Blocked cards stay held until you explicitly unblock them.

!!! tip "Pick the shape that feels right"
    If you want a simple list with one worker, start with HomeSI Orchestrator. If you want to organize specialists and their handoffs, explore Hermes Built-in. You can change your choice later.

## Switch modes on your HomeSI

The Task board automation control comes with a HomeSI update. If you don't see it yet, the on-screen switch is not available on your box yet.

1. Open **Admin Mode**, then **SI**.
2. Find **Task board automation**.
3. Choose **HomeSI Orchestrator**, **Hermes Built-in**, or **Off**.
4. Click **Save** and enter your PIN if prompted.
5. Check the displayed status to see the selected mode.

Each switch stops the outgoing manager before starting the incoming one. If the status ever shows **Mixed**, choose a mode and click **Save** to reconcile it.

!!! note "For the assistant"
    Change the manager only at the owner's request. The PIN-gated `POST /api/v1/hermes/kanban/manager` accepts `{}` to read `position`, `dispatch_in_gateway`, and `routine_enabled` from the final `after` stage of the chord receipt. To switch, send `{"position": "ours"}`, `{"position": "theirs"}`, or `{"position": "none"}`. Read the final state after the move; `mixed` can be reconciled by selecting a mode and saving again.

## See also

- [Ask Hermes for a hand](ask-hermes.md)
- [Edit Hermes configuration](hermes-config.md)
