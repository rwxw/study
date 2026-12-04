# p129-fig1

p129 source datapath. PC->instructionmemory and+4; +4->branchadder andPCMUX0; instruction31:26->Control;25:21->RFread1;20:16->RFread2 andRegDstMUX0;15:11->RegDstMUX1;15:0->signextend;5:0->ALUcontrol. RegDstMUX->RFwritereg. RFread1->ALUA;read2->ALUSrcMUX0 andmemorywritedata; signextend->ALUSrcMUX1 andshiftleft2->branchadder. ALUresult->memoryaddress andMemtoRegMUX0, memoryread->MUX1, MUXoutput->RFwritedata. ALUzeroANDcontrolBranch->PCMUXselect; branchadder->PCMUX1. Eightcontrolsignals toexacttargets RegDst/Branch/MemRead/MemtoReg/ALUOp/MemWrite/ALUSrc/RegWrite. No extra pipeline register or inferred instruction answer.

Manual source comparison, no electrical simulation.
