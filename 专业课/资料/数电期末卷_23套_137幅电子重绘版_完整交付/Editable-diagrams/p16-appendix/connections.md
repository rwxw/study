# p16-appendix connection and port table

Source evidence: `figures/p16-appendix.png` and 300 dpi `source-pages-hi/page-016.png`, both opened visually. This is one appendix composite containing eight symbol drawings: a gate-level 555, one 8:1 MUX, two 74LS148 symbol conventions, two 74LS138 conventions, and two 74160 conventions (the paired conventions are grouped under their respective appendix headings).

## Gate-level 555

| element | terminal | net / disposition |
|---|---|---|
| divider upper 5 kOhm | top | pin 8 / `VCC` |
| divider upper 5 kOhm | bottom | upper reference `VR1`, also pin 5 / `VCO` |
| divider middle 5 kOhm | top/bottom | `VR1` / `VR2` |
| divider lower 5 kOhm | top/bottom | `VR2` / pin 1 ground |
| comparator `C1` | `+` | upper reference `VR1` |
| comparator `C1` | `-` | pin 6 threshold input `vI1` |
| comparator `C1` | output `vC1` | one input of upper NAND `G1` |
| comparator `C2` | `+` | pin 2 trigger input `vI2` |
| comparator `C2` | `-` | lower reference `VR2` |
| comparator `C2` | output `vC2` | one input of lower NAND `G2` |
| upper NAND `G1` | three inputs | `vC1`, reset pin 4, feedback from lower-gate output `Q` |
| upper NAND `G1` | output | active-low `Qbar`; cross-feedback to `G2` |
| lower NAND `G2` | inputs | `vC2`, feedback from `G1` output `Qbar` |
| lower NAND `G2` | output | `Q`; cross-feedback to `G1` and lower input of `G3` |
| reset pin 4 | branch | third input of `G1` and upper input of `G3` |
| NAND `G3` | inputs | reset pin 4, latch output `Q` |
| NAND `G3` | output | active-low node feeding inverter `G4` and the discharge-transistor base resistor |
| inverter `G4` | output | pin 3 |
| discharge transistor `TD` | collector | pin 7 / `DISC` |
| discharge transistor `TD` | emitter | pin 1 / ground |
| discharge transistor `TD` | base | through resistor from `G3` output node |

The p16 gate numbering and reset topology are followed directly: upper latch gate `G1`, lower latch gate `G2`, following NAND `G3`, and inverter `G4`. Main-agent QA rejected the initial latch-feedback routing through gate bodies. It reuses the already source-verified p10 gate geometry only after comparing the p16 network, then explicitly renames G2/G3/G4/G1 to G1/G2/G3/G4, reference nodes to VR1/VR2, reset to RD-bar, adds the source ground, and restores rectangular resistor style. Every port/polarity is rechecked against p16; this is not a generic replacement picture.

## 8:1 MUX

| port group | polarity / disposition |
|---|---|
| `EN` | active-low input bubble, open external stub |
| `A0`, `A1`, `A2` | three open selection inputs |
| `D0..D7` | eight independent open data inputs |
| `Y` | open true output |
| `Ybar` | open complemented output with bubble |

The scan cuts the lower edge of the original MUX outline; the redraw closes only the non-electrical outer rectangle and does not invent any additional port or connection.

## 74LS148 priority encoder symbols

| convention | ports |
|---|---|
| IEC `HPRI/BIN` | eight active-low inputs `0/Z10..7/Z17`, active-low enable `EN0/V18`, active-low status outputs `Ys` and `Yex`, active-low encoded outputs printed `0a..2a`; all open |
| rectangular `74LS148(2)` | eight active-low top inputs `I7..I0`, active-low left enable `S`, active-low right status `Ys`, active-low bottom outputs `Yex`, `Y2`, `Y1`, `Y0`; all open |

## 74LS138 decoder symbols

| convention | ports |
|---|---|
| IEC `BIN/OCT` | open numbered inputs `0..2`, one active-high and two active-low enable inputs grouped under `&`/`EN`, and eight numbered active-low outputs `0..7` |
| rectangular `74LS138` | top open inputs `A0..A2`, `S1`, active-low `S2/S3`; bottom eight active-low open outputs `Y0..Y7` |

## 74160 counter symbols

| convention | ports |
|---|---|
| IEC `CTRDIV10` | active-low reset, active-low load shown with the printed M1/M2 branch, `ET`, `EP`, positive-edge `CP`, terminal count `C`, parallel open inputs `D0..D3`, open outputs `Q0..Q3`, and weights `[1],[2],[4],[8]` |
| rectangular `74160` | open top inputs `D0..D3`, open left `EP/ET/CP`, open right terminal count `C`, active-low open right `LD/RD`, and open bottom `Q0..Q3` |

All module ports are intentionally left externally unconnected. Repeated ground symbols occur only inside the 555 internal circuit where shown by the source. No functional test circuit, answer connection, package pinout, or electrical simulation was added.
