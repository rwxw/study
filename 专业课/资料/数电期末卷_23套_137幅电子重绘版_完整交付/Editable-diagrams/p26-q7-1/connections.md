# p26-q7-1 — twelve-transistor source trace

Evidence: actual crop, full page 026 and enlarged internal region opened. Preserve segmented-channel, four-terminal MOS drawings and their body arrows, rather than replace with a generic Schmitt block. Source has input protection box, 12 transistor symbols, three stages and shared rails. For unlabeled MOS channel ends use upper/lower or left/right descriptions, not guessed package pins.

| device | gate | channel endpoints | body connection/arrow in source |
|---|---|---|---|
| T1 | protected input I | VDD, P | upper terminal VDD; arrow right |
| T2 | I | P, X | upper terminal P; arrow right |
| T3 | I | X, N | lower terminal N; arrow left |
| T4 | I | N, GND | lower terminal GND; arrow left |
| T5 (horizontal, gate below) | X | left=P, right=GND | body left=P; arrow up |
| T6 (horizontal, gate above) | X | left=N, right=VDD | body left=N; arrow up |
| T7 (gate on right) | W | upper=VDD, lower=X | body upper=VDD; arrow left |
| T8 (gate on right) | W | upper=X, lower=GND | body lower=GND; arrow right |
| T9 | X | upper=VDD, lower=W | body upper=VDD; arrow right |
| T10 | X | upper=W, lower=GND | body lower=GND; arrow left |
| T11 | W | upper=VDD, lower=O | body upper=VDD; arrow right |
| T12 | W | upper=O, lower=GND | body lower=GND; arrow left |

I is output of input protection, X is printed vO′, O is vO. W is shaping-pair joined channel output AND T7/T8 feedback gates AND T11/T12 buffer gates. T7/T8 joined channel X is **not** W. W horizontal crossing the VDD vertical feed has no junction. Keep all body ties distinct from gates; never wire across a transistor channel. Dotted stage dividers are not conductors. No simulation or repaired-design claim.
