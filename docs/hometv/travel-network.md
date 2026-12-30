# Travel and network

Your HomeTV can feel at home in your living room or come along for the trip. Its network posture switch has two choices: **Open Home** for normal home network access and **Armored (Tailscale Only)** when you want outbound traffic to use Tailscale only.

```text
  At home:  Open Home ──► normal home network access
  Away:     Armored   ──► Tailscale network
```

## Before you travel

1. Open Settings and choose **Rebis**.
2. In the Tailscale section, choose **Connect** and complete any sign-in the screen requests. Check that the connection says **Connected**.
3. Choose **Switch to Armored (Tailscale Only)**. Check that the posture shown is **Armored (Tailscale Only)**.

!!! info "No quiet detour"
    In Armored mode outbound traffic is allowed over Tailscale only. If Tailscale is unavailable, HomeTV does not silently fall back to a direct internet connection. Connect Tailscale and try again if switching is refused.

## When you are home

Open the same page and choose **Switch to Open Home** for normal home network access. The page shows the current posture and connection; use **Refresh** if you need to read them again. A failed or uncertain change is a reason to refresh and check, not to assume the switch worked.

!!! note "For the assistant"
    Read `network/rebis/status`. With the owner's approval, call `network/rebis/toggle` with `open-home`, `armored-wild`, or `toggle`, then read status again.

    HomeTV serves `POST /api/v1/network/tailscale/status`, `POST /api/v1/network/tailscale/up`, `POST /api/v1/network/tailscale/down`, and `POST /api/v1/network/tailscale/authkey`. The `network/tailscale/tailnet` route is on HomeServer, not HomeTV. Never request or expose a credential value; let the owner handle sign-in directly.
