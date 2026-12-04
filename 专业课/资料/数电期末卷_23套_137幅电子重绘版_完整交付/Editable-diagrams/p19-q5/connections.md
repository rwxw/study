# p19-q5 connection table

Source evidence: `figures/p19-q5.png` and `source-pages-hi/page-019.png`, both opened visually. The enlarged QA crops were used to distinguish junction dots from wire crossings.

| source | destination | polarity / note |
|---|---|---|
| external `CLK` | 74193 `CLK_U` | direct, positive-edge triangle shown |
| 74193 `CO'` | upper input of AND | active-low carry output loops around the top and crosses the CLK wire without a junction |
| external pulse `R` | lower input of AND | open external input with the small pulse sketch retained |
| AND output | 74193 `LD'` | drives the bubbled active-low load input |
| ground | 74193 `R_D`, `A`, `C`, `D` | one common grounded rail with explicit junction dots |
| logic `1` | 74193 `CLK_D`, `B` | common high rail with a junction at `CLK_D` |
| 74193 `BO'` | open stub | no downstream connection |
| 74193 `Q_A`, `Q_B`, `Q_C` | 74151 `A_0`, `A_1`, `A_2` | independent selection lines, respectively |
| 74193 `Q_D` | 74151 `D_5` | independent data line; it crosses the grounded/high rails without junction dots |
| ground | 74151 `D_0`, `D_1`, `D_2`, `D_4` | common low-data rail |
| logic `1` | 74151 `D_3`, `D_6`, `D_7` | common high-data rail |
| ground | 74151 bubbled `S` | active-low enable asserted |
| 74151 `Y` | external `Y` | true output |
| 74151 complemented output | open stub | bubbled output remains unconnected |

No omitted crossing is treated as a junction. The counter's `CO'` feedback loop crosses `CLK` at the left without a dot, and the `Q_D` data line crosses unrelated vertical rails without dots.
