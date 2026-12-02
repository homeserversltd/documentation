---
needs: coronatio
---

# Physical Setup & Connection

## Hardware Requirements

Your HomeServer package includes everything you need to get started:

- **Power adapter** included with your HomeServer
- **Ethernet cable** for network connectivity
- **USB storage devices** (optional, for expanded NAS storage)

## Initial Connection

### Step 1: Physical Setup
- **Connect your device** following the included hardware setup guide
- **Ensure network connectivity** via Ethernet cable to your router/switch
- **Power on the device** and wait for the boot sequence to complete (typically 2-3 minutes)

### Step 2: Network Integration
- **Verify network connectivity** by checking your router's connected devices
- **Note the assigned IP address** for troubleshooting if needed
- **Ensure firewall settings** allow local network communication

## Troubleshooting Connection Issues

### Common Issues
- **No network connectivity**: Check cable connections and router status
- **Device not appearing**: Verify DHCP is enabled on your router
- **Slow boot times**: Allow up to 5 minutes for initial setup

!!! note "WAN/LAN down or only works with cables in at boot"
    If the device has no network, or only gets an address when cables were **plugged in before power-on**, ensure Ethernet cables are connected before booting. On some hardware (e.g. certain MiniForum units), the NIC will not come up until the BIOS power-management options are adjusted. See [NIC link down (BIOS power management)](../admin/troubleshooting.md#nic-link-down-bios) in the troubleshooting section.

### Network Requirements
- **DHCP enabled** on your local router
- **Standard home network** (192.168.x.x or 10.x.x.x ranges)
- **No network isolation** between devices

## Next Steps

Once your HomeServer is physically connected and powered on, proceed to [Initial Network Access](setup-network.md) to begin configuration. 