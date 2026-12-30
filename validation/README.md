# Evidence protocol

The CSV is a test plan. PENDING means that this repository contains no verified live result for that case. IT_OTHER and OT_OTHER are hypothetical controls that require separate test endpoints.

1. Record the VM snapshot, UTC time and effective alias membership. Confirm that the simulator listens on the intended interface.
2. Start with F01. Record the client result, the matching firewall state and the three decoded values from the [fixture](../docs/modbus.md).
3. For F02 through F04, change only the indicated port, source or destination. Use a fresh session. Correlate the attempt with a matching firewall deny log.
4. For F05, distinguish a new OT-initiated connection from a reply to F01.
5. Record PASS only when observed behavior and evidence agree with the expected decision. Use FAIL for a demonstrated contradiction and INCONCLUSIVE for missing evidence.

Before sharing a result, replace addresses and usernames with role names. Keep raw captures and exports outside the repository.

| Case | UTC time | Client observation | Firewall rule | Sanitized evidence | Verdict |
| --- | --- | --- | --- | --- | --- |
| F01 | Pending | Pending | Pending | Pending | PENDING |

The offline checker deliberately ignores the live verdict when evaluating the design. To test its failure path, change one expected outcome in a disposable copy and verify that it exits with a nonzero status.
