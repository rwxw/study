# p130-fig2

p130: PC->InstMemoryaddr->IR->GPRrs1/rs2 andImmExt; ws openleftstub; GPRwe opentop. rd1 through4waybypass->A->ALUtop;rd2 through4waybypass->2wayImmMux->B->ALUbottom, same bypassraw->MD1. ImmExt->2wayMux. ALU->Y->DataMemoryaddr; MD1through3waybypass->MD2->wdata. A/B through3waybypass->A2/B2->secondALU. Rinput3way fromMemoryrdata,secondALU,Y;Routput->GPRwd andbypass. Fourway muxes receive own rd, currentALU, pre-Rmergedresult, registeredR. Threeway muxes receive ownA/B/MD1,pre-Rmergedresult,registeredR. Y output only memoryaddress and RinputMUX, NOT a forwardingbus. Source crosses without dots except actual branch junctions. No invented controls.

Manual source comparison, no electrical simulation.
