# p8-q4 connection table

Source evidence: `figures/p8-q4.png` and 300 dpi `source-pages-hi/page-008.png`, both opened visually.

| element | terminal | net / visible disposition |
|---|---|---|
| CTRDIV16 (74161 block) | `CT=0` active-low bubble | separate open input stub at upper left |
| CTRDIV16 | `M1` active-low bubble | tied at the visible left junction to `M2` |
| CTRDIV16 | `M2` | tied to `M1` junction; no additional source is shown |
| CTRDIV16 | `G3` | separate open input stub |
| CTRDIV16 | `G4` | separate open input stub |
| CTRDIV16 | `C5/2,3,4+` clock | separate open input stub with positive-edge triangle |
| CTRDIV16 | `3CT=15` | separate right-side terminal-count output |
| CTRDIV16 | four state outputs | run downward into the four-row weight table `[1]`, `[2]`, `[4]`, `[8]` |
| weight table | left/right ends of all four rows | independent open terminals centered within each row; they do not lie on or join the horizontal row separators |

Visible control labels and the M1 bubble were preserved. The scan does not provide package pin numbers and none were inferred. No electrical simulation was attempted.
