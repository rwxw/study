# p41-q5 state-transition table

Source evidence: `figures/p41-q5.png` and `source-pages-hi/page-041.png`, both opened visually.

| transition | label(s) |
|---|---|
| S0 -> S1 | `0/0`, `1/1` |
| S1 -> S2 | `1/0` |
| S2 -> S3 | `X/1` |
| S3 -> S4 | `X/0` |
| S4 -> S5 | `X/1` |
| S5 -> S6 | `0/1`, `1/0` |
| S6 -> S7 | `0/0` |
| S7 -> S0 | `X/1` |
| S6 -> S0 | `1/0` |
| S1 -> S4 | `0/0` |

The source annotation `输入m/输出y` is retained. No inferred transition is added.
