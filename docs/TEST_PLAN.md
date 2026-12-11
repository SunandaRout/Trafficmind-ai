# Testing and evaluation plan

Use recorded or synthetic traffic only; never test with public-road signal equipment.

| Metric | Method | Proposal's suggested prototype target |
|---|---|---|
| Detection | Precision, recall, mAP@0.5 on unseen clips | mAP@0.5 > 0.80; report honestly |
| Counting error | abs(AI count - manual count) / manual count over 10-minute clips | <10% |
| Processing speed | FPS per stream, all streams active | 10–15 FPS per stream |
| Latency | Frame capture to dashboard update | 1–2 seconds |
| Queue estimate | Compare calibrated estimate with measured reference | within ~15% |
| Safety | Conflicting commands and network/camera failures | zero conflicting greens |
| Adaptive benefit | Same demand, fixed-time vs adaptive simulation | report delay, queue and throughput |

Test empty and busy roads, arrival bursts, >120s wait fairness, invalid commands, dashboard disconnect, video loss and night/rain clips. Targets are suggestions, not measured achievements.
