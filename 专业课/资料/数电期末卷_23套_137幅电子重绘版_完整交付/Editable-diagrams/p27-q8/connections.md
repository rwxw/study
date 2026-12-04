# p27-q8 — state graph source trace

Actual noisy crop, full page 027 and 3× top/bottom magnifications opened. Transcribe source literal ASCII `!` and `||`, not a newly inferred reset convention. Four states Idle, Start, Stop, Clear.

| from | to | literal transition text |
|---|---|---|
| Idle | Idle | !Reset/F=0 G=0 |
| Idle | Start | A/G=0 |
| Start | Idle | !Reset/F=0 G=0 |
| Start | Stop | !A |
| Stop | Idle | !Reset/F=0 G=0 |
| Stop | Clear | A/F=1 |
| Clear | Idle | !Reset || !A/F=0 G=1 |

No transitions, priorities, default outputs or self-loops added from a conventional FSM. Noise removed, directed topology and shown labels preserved. No truth-table answer inferred.
