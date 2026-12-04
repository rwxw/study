# p53-q6 system interconnection table

Source evidence: `figures/p53-q6.png` and `source-pages-hi/page-053.png`, both opened visually.

| source / node | destination |
|---|---|
| controller `LDRA` | load-control input of register RA |
| controller `LDRB` | load-control input of register RB |
| external input `X` | data input of RB |
| RA/RB data paths | the two comparator operands through the two source-shown tri-state drivers |
| controller `CAP` | common enable wiring of the tri-state-driver pair |
| comparator `A>B` | feedback input of the controller |

Main-agent 3x source recheck: the single outlined bus branches from RB output before its buffer and enters RA at the bottom. It is RB-to-RA, not RA-to-RB, and there are no two additional cross-register buses. CAP crosses the RA data bus without joining. Comparator A>B exits its top and returns left into the controller. Input X enters RB; LDRA/LDRB are separate control arrows. No bus widths or bit indexing inferred.
