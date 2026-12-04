# p30-q3 connection table

Source evidence: `figures/p30-q3.png` and `source-pages-hi/page-030.png`, both opened visually.

| source | destination | note |
|---|---|---|
| external `A` | `D_X` and upper XOR input | branch dot shown on the A rail |
| external `B` | lower NAND input | continuous input rail |
| `Q_X` | upper NAND input | independent from the crossing `Q_Y` route |
| NAND output | `D_Y` | active-low output bubble, routed down and back to the lower D flip-flop |
| `Q_Y` | lower XOR input | routed upward; crossings with other wires have no junction dots |
| XOR output | external `Z` | open output stub |
| `Qbar_X`, `Qbar_Y` | open | no downstream connection |
| both `Clk` pins | open clock terminals | positive-edge triangles; the source does not draw a common clock wire |

Only the branch on input `A` and the source's explicit junctions are connected. Crossings without dots remain separate.
