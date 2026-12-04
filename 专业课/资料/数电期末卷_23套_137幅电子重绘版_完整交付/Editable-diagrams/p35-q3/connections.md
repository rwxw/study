# p35-q3 connection and waveform table

Source evidence: `figures/p35-q3.png` and `source-pages-hi/page-035.png`, both opened visually; the circuit region was also enlarged 4x/8x.

| source / node | destination |
|---|---|
| constant `1` | FF1 D input and active-low S input |
| `A` | FF1 positive-edge clock |
| common `CP` | negative-edge clock inputs of FF2 and FF3 |
| `Q1` | upper input of the upper `>=1` block |
| `Q2` | lower input of the upper `>=1` block and upper input of the left-facing lower `>=1` block |
| `Q3` | tied J/K inputs of FF2 and lower input of the left-facing lower `>=1` block |
| upper `>=1` output | FF3 J input and upper input of the output `>=1` block |
| constant `1` | FF3 K input |
| left-facing lower `>=1` bubbled output | active-low R input of FF1 |
| `Q3` | lower input of the output `>=1` block |
| output `>=1` | `Y` |

The complementary outputs of the three flip-flops are open stubs. Only the source-provided `A` and numbered `CP` waveforms are drawn; no requested Q/Y answer waveform is supplied.
