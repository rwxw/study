# p86-q9 connection table

Source evidence: `figures/p86-q9.png` and `source-pages-hi/page-086.png`, both opened visually; the complete data path was enlarged 2x.

| source | destinations |
|---|---|
| mux output | Stack `Din` |
| `push` | Stack `PUSH` |
| `en` | Stack `EN` |
| Stack `Dout` | A-register input, B-register input, mux input `01`, and DMem address `A` |
| `enA` | A-register enable |
| A-register output | ALU input `A` |
| `enB` | B-register enable |
| B-register output | ALU input `B` and DMem `Din` |
| sign-extended immediate | mux input `00` |
| ALU output | mux input `10` |
| DMem `Dout` | mux input `11` |
| `src` | mux select |
| `we` | DMem `WE` |
| `sel` | ALU function select |

ALU selection legend from the source: `00 add`, `01 sub`, `10 pass A`, `11 pass B`.

The ALU-output-to-mux-10 path crosses the B-register-to-DMem-Din vertical path without a junction. The register and memory clock triangles have no external clock wire in the source, so none was added.
