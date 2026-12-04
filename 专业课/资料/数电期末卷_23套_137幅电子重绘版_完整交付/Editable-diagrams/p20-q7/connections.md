# p20-q7 state-transition table

Source evidence: `figures/p20-q7.png` and `source-pages-hi/page-020.png`, both opened visually.

| state | state outputs shown inside node | outgoing transition |
|---|---|---|
| `Idle` | `nxt = 0`, `first = 0` | `nw = 1` to `Tap1` |
| `Tap1` | `select = 0`, `first = 1` | unlabeled to `Tap2` |
| `Tap2` | `select = 1`, `first = 0` | unlabeled to `Tap3` |
| `Tap3` | `select = 2` | unlabeled to `Tap4` |
| `Tap4` | `select = 3`, `nxt = 1` | `nw = 0` to `Idle`; `nw = 1` to `Tap1` |

`RESET` points directly into `Idle`. The source's side legends are retained: inputs are `reset`, `nw`; outputs are `select`, `first`, `nxt`. Unlabeled perimeter arrows are not assigned invented conditions.
