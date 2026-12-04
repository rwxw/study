# p9-q6-2 connection table

Source evidence: `figures/p9-q6-2.png` and 300 dpi `source-pages-hi/page-009.png`, visually retraced after QA rejection of the first draft.

| element | terminal | net / disposition |
|---|---|---|
| input `X` | top bus | upper input of A1, upper input of A2, and upper input of output gate AY |
| A1 (`&`) | lower input | output of right-to-left inverter N1 |
| A1 | output | FF1 `D` |
| FF1 | clock | common `CP` through an input bubble and triangle: falling-edge triggered |
| FF1 | `Q1` | short open labelled output |
| FF1 | complementary output bubble | upper right-side input of feedback NAND A3 |
| A2 (`&`) | lower input | active-low output net of feedback NAND A3 |
| A2 | output | FF2 `D` |
| FF2 | clock | common `CP` through an input bubble and triangle: falling-edge triggered |
| FF2 | `Q2` | lower input of output gate AY |
| FF2 | complementary output bubble | lower right-side input of feedback NAND A3 |
| feedback NAND A3 (`&`) | two right-side inputs | FF1 complement, FF2 complement |
| feedback NAND A3 | active-low left-side output | central feedback net; branches upward to A2 and left into N1 |
| inverter N1 (`1`) | right-side input | central feedback net |
| inverter N1 | active-low left-side output | A1 lower input |
| output gate AY (`&`) | inputs | `X`, `Q2` |
| output gate AY | output | `Y` |
| waveform area | `CP`, `X` | only the two printed input waveforms; no `Q1`, `Q2`, or `Y` answer waveform is filled |

Both lower feedback blocks are intentionally drawn right-to-left, matching the bubbles and wire directions in the source. Every feedback line terminates at a named gate or flip-flop port. No electrical simulation was performed.
