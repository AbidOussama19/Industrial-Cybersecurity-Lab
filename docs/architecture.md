# Architecture and design decisions

## Where the boundary sits

The IT and OT guests use separate VirtualBox internal networks. pfSense routes between them. The host uses a separate management interface. A WAN adapter provides lab connectivity. Review guest adapters and host routes before interpreting a test, since an extra shared interface can introduce a second path.

| Zone | Role in the lab | Design decision |
| --- | --- | --- |
| IT | Windows Server 2025 runs AD DS and DNS | Domain members use the domain DNS service to locate directory services. The server also acts as a temporary test client. |
| OT | Ubuntu exposes a simulated process through PyModbus | The fixture uses TCP 5020. The standard port 502 is a separate negative control. |
| Management | Host accesses the firewall | Compare the HTTPS certificate with the console reference and record the time of the check. |
| Monitoring | Security Onion receives Windows events | Validate host events separately from packet capture. |

## Rule review

The observed IT rule set places the designated client to simulator TCP 5020 exception above a broad inter-zone block. The OT interface also showed a block toward IT. The reverse-direction exercise concerns a new connection initiated from OT. Replies in an established session are a different case.

For a repeat run, inspect the source and destination aliases, check for overlapping floating rules or translations, and record the rule that handled each new connection. A client timeout alone leaves the cause unresolved.

## Industrial design rationale

The Purdue model helps describe enterprise and control functions. This lab collapses several functions onto two guests, so it cannot demonstrate a full hierarchy. The IEC 62443 concepts of zones and conduits inform how I document each boundary, the permitted endpoints and the purpose of the exchange.

A domain controller is a poor long-term process client because directory administration and process access share a failure domain. My next design step is to move reads to a dedicated client, then evaluate an intermediary in an industrial DMZ. The acceptance criterion is that the domain controller loses direct OT access while the required measurements remain available through the approved path.

## Monitoring backlog

Validate a mirrored traffic source before interpreting missing alerts. Compare one known lab transaction with a time-aligned network observation. Keep packet evidence separate from Windows 4625 records. Document the sensor interface and time offset in the private lab notebook.
