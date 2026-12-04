# p22-appendix port table

Source evidence: `figures/p22-appendix.png` and `source-pages-hi/page-022.png`, both opened visually. The appendix contains two independent symbols; every external stub remains open.

## 74161 counter symbol

| side / port | disposition |
|---|---|
| left `CR'` | active-low bubbled reset, open |
| left `LD'` | active-low bubbled load, with the printed M1/M2 branch, open |
| left `P`, `T` | count-enable inputs, open |
| left `CP` | positive-edge clock triangle, open |
| right `Q_C` | terminal-count output, open |
| lower data block `A..D` | four open parallel inputs |
| lower data block `Q_A..Q_D` | four open outputs with weights `[1]`, `[2]`, `[4]`, `[8]` |

## 74151 multiplexer symbol

| side / port | disposition |
|---|---|
| upper-left `EN` | active-low bubble, open |
| following three left stubs | selection inputs `0..2`, open |
| lower eight left stubs | data inputs `0..7`, open |
| right upper output | true output, open |
| right lower output | complemented bubbled output, open |

No package pin numbers, functional wiring, or test circuit was added.
