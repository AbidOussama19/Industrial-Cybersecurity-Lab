# Industrial Cybersecurity Lab

**Can one designated IT client read process data while other cross-zone traffic stays blocked?**

I built a small VirtualBox environment to study this question. The most useful distinction in the lab is between a firewall rule, an established connection and a successful process read. Each requires different evidence.

```mermaid
flowchart TD
    M["Management host"] -->|HTTPS| F["pfSense"]
    I["IT · Windows Server 2025 · AD DS and DNS"] -->|Designated client| F
    F -->|TCP 5020| O["OT · Ubuntu and PyModbus"]
    O --- R["Temperature · Pressure · Speed"]
    I -. Windows security events .-> S["Security Onion"]
```

The diagram represents logical flows. The monitoring exercise was separate from the segmentation tests.

## Findings

| Question | Evidence available | Limit |
| --- | --- | --- |
| Is the exception ordered correctly? | The IT interface showed a TCP 5020 pass rule above the general IT to OT block. | Alias membership and live traffic require separate checks. |
| Did the management endpoint present the expected certificate? | A TLS comparison from the host matched the certificate obtained at the pfSense console. | This was a point-in-time comparison. |
| Can I see failed logins? | A Windows Security event 4625 was observed in Security Onion during a separate exercise. | Packet visibility across the firewall remains unverified. |
| Did all process reads and negative controls pass? | The expected values and policy are documented. | Live evidence is still pending in the published matrix. |

## Explore the lab

1. [Architecture, identity and design trade-offs](docs/architecture.md)
2. [Modbus fixture and acceptance checks](docs/modbus.md)
3. [Validation procedure](validation/README.md) and [flow matrix](validation/flows.csv)

Run the offline policy check from the repository root with Python 3.10 or later.

```sh
python3 validation/check.py
```

The checker compares a simplified policy model with five expected outcomes. It opens no sockets and cannot certify a live firewall.

## Scope

This repository contains an engineering case study and a reproducible offline exercise. It excludes VM disks, credentials, raw traffic, private addresses and device configuration exports. The DMZ is a proposed extension. No production deployment or IEC 62443 compliance claim is made.
