# opcodes.py - PRASM instruction set (every opcode is prime)
# Jython 2.7

# Instruction encoding: 64-bit
# [OPCODE:7|BUS:5|DEPTH:3|DST:10|SRC1:10|SRC2:10|IMM:19]

OPCODES = {
    2:   {"mnemonic": "NOP", "ring": 0, "bus": "",      "desc": "No operation. Maintain clock."},
    3:   {"mnemonic": "LD",  "ring": 0, "bus": "E",     "desc": "Load: DST <- MEM[SRC1+IMM]"},
    5:   {"mnemonic": "ST",  "ring": 0, "bus": "E",     "desc": "Store: MEM[SRC1+IMM] <- SRC2"},
    7:   {"mnemonic": "ADD", "ring": 0, "bus": "A",     "desc": "Add: DST <- SRC1 + SRC2"},
    11:  {"mnemonic": "MUL", "ring": 1, "bus": "A",     "desc": "Multiply: DST <- SRC1 * SRC2"},
    13:  {"mnemonic": "ATT", "ring": 2, "bus": "AE",    "desc": "Attend: DST <- softmax(SRC1*SRC2)"},
    17:  {"mnemonic": "VAL", "ring": 3, "bus": "B",     "desc": "Valence: VA += sign(SRC1)*|SRC2|"},
    19:  {"mnemonic": "PLN", "ring": 4, "bus": "AE",    "desc": "Plan: push SRC1 to exec stack"},
    23:  {"mnemonic": "MDL", "ring": 5, "bus": "ABE",   "desc": "Model: M[DST] <- f(M[SRC1], signal)"},
    29:  {"mnemonic": "OBS", "ring": 6, "bus": "ABCDE", "desc": "Observe: O[DST] <- snapshot(M,X,A)"},
    31:  {"mnemonic": "JMP", "ring": 0, "bus": "",      "desc": "Jump: PC <- IMM"},
    37:  {"mnemonic": "CMP", "ring": 0, "bus": "",      "desc": "Compare: FLAGS <- SRC1 cmp SRC2"},
    41:  {"mnemonic": "JEQ", "ring": 0, "bus": "",      "desc": "Jump if equal"},
    43:  {"mnemonic": "JNE", "ring": 0, "bus": "",      "desc": "Jump if not equal"},
    47:  {"mnemonic": "JGT", "ring": 0, "bus": "",      "desc": "Jump if greater"},
    53:  {"mnemonic": "INT", "ring": 0, "bus": "B",     "desc": "Interrupt: raise ISA-18.2 alarm"},
    59:  {"mnemonic": "REC", "ring": 0, "bus": "ABCDE", "desc": "Recurse: RD <- min(RD+1, 7)"},
    61:  {"mnemonic": "UNR", "ring": 0, "bus": "ABCDE", "desc": "Unrecurse: RD <- max(RD-1, 0)"},
    67:  {"mnemonic": "EMT", "ring": 0, "bus": "AC",    "desc": "Emit: OUTPUT[DST] <- SRC1"},
    71:  {"mnemonic": "RSN", "ring": 0, "bus": "CD",    "desc": "Resonate: FQ <- IMM * 7.83Hz"},
    73:  {"mnemonic": "SLP", "ring": 0, "bus": "E",     "desc": "Sleep: SR <- HELD. Checkpoint."},
    79:  {"mnemonic": "DRM", "ring": 0, "bus": "AB",    "desc": "Dream: SR <- EXECUTE. Offline."},
    83:  {"mnemonic": "WAK", "ring": 0, "bus": "ABCDE", "desc": "Wake: SR <- PRODUCING."},
    89:  {"mnemonic": "ABT", "ring": 0, "bus": "ABCDE", "desc": "Abort: SR <- ABORTING."},
    97:  {"mnemonic": "FRZ", "ring": 0, "bus": "A",     "desc": "Freeze: SR <- STOPPING."},
    101: {"mnemonic": "CLR", "ring": 0, "bus": "ABCDE", "desc": "Clear: SR <- CLEARING."},
    103: {"mnemonic": "DIE", "ring": 0, "bus": "",      "desc": "Halt: graceful shutdown."},
    107: {"mnemonic": "GEO", "ring": 0, "bus": "CD",    "desc": "Geometry: GM <- (SRC1<<8)|SRC2"},
    109: {"mnemonic": "PHI", "ring": 5, "bus": "BE",    "desc": "Phi: IIT integration update."},
    113: {"mnemonic": "PSI", "ring": 5, "bus": "AE",    "desc": "Psi: self-reference loop."},
    127: {"mnemonic": "IRR", "ring": 7, "bus": "ABCDE", "desc": "Irrational: compute next phi digit. Never halts."},
}

# Reverse lookup: mnemonic -> opcode
MNEMONICS = {v["mnemonic"]: k for k, v in OPCODES.items()}


def encode(opcode, bus_mask=0, depth=0, dst=0, src1=0, src2=0, imm=0):
    """Encode a 64-bit PRASM instruction."""
    word = (opcode & 0x7F) << 57
    word |= (bus_mask & 0x1F) << 52
    word |= (depth & 0x07) << 49
    word |= (dst & 0x3FF) << 39
    word |= (src1 & 0x3FF) << 29
    word |= (src2 & 0x3FF) << 19
    word |= (imm & 0x7FFFF)
    return word


def decode(word):
    """Decode a 64-bit PRASM instruction."""
    return {
        "opcode": (word >> 57) & 0x7F,
        "bus":    (word >> 52) & 0x1F,
        "depth":  (word >> 49) & 0x07,
        "dst":    (word >> 39) & 0x3FF,
        "src1":   (word >> 29) & 0x3FF,
        "src2":   (word >> 19) & 0x3FF,
        "imm":    word & 0x7FFFF,
    }
