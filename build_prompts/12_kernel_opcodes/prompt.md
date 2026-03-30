# 12 KERNEL OPCODES
Implement kernel/opcodes.py: PRASM instruction set.
Every opcode is prime: NOP=2, LD=3, ST=5, ADD=7, MUL=11,
ATT=13, VAL=17, PLN=19, MDL=23, OBS=29, JMP=31, etc.
64-bit encoding: [OP:7|BUS:5|DEPTH:3|DST:10|SRC1:10|SRC2:10|IMM:19].
encode() and decode() functions. IRR=127 reserved (never halts).
