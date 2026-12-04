# p25-q4 — source trace

Actual crop opened. Three JK symbols, all C1 clocks share CP and have a bubble followed by an edge triangle (negative edge). Complementary Q outputs also have bubbles.

| net/component | connections |
|---|---|
| CP | C1 of all three JKs; not lower feedback bus |
| constant 1 | K1 only |
| Q1 | J2 and first input of small AND at J3 |
| Q2 | second input of small AND at J3 and lower input of top backward NAND |
| Q3 | upper input of top backward NAND |
| top NAND output | J1; output is on left, bubble on left |
| small AND at J3 | inputs Q1,Q2; output J3 |
| Qbar1 | upper input of lower forward AND |
| Qbar3 | lower input of lower forward AND, long bottom return |
| lower AND output | K2 |
| Qbar2 | K3 |

Both lower long feedback wires cross CP risers without junctions. All top feedback nets cross without junctions except explicit Q1 and Q2 branch points. No state values or answers added.
