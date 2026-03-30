#!/usr/bin/env python
# assembler.py - PRASM assembler: text -> binary
# Jython 2.7

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from kernel.opcodes import MNEMONICS, OPCODES, encode
from kernel.buses import bus_mask_from_str


def parse_register(token):
    """Parse register token like 'S0', 'M127', '#0xFF'."""
    if not token:
        return 0
    token = token.strip().rstrip(",")
    if token.startswith("#"):
        # Immediate value
        val = token[1:]
        if val.startswith("0x") or val.startswith("0X"):
            return int(val, 16)
        return int(val)
    if token.startswith("[") and token.endswith("]"):
        inner = token[1:-1]
        if "+" in inner:
            parts = inner.split("+")
            return parse_register(parts[0])
        return parse_register(inner)
    if token.startswith("@"):
        return 0  # label - resolved in second pass
    # Register: prefix + number (e.g. S0, M127)
    prefix = ""
    for ch in token:
        if ch.isalpha() or ch == "_":
            prefix += ch
        else:
            break
    num = token[len(prefix):]
    try:
        return int(num) if num else 0
    except ValueError:
        return 0  # symbolic label, resolved at link time


def assemble_line(line):
    """Assemble a single PRASM line to a 64-bit word."""
    line = line.strip()
    if not line or line.startswith(";") or line.startswith("@"):
        return None
    # Remove inline comments
    if ";" in line:
        line = line[:line.index(";")].strip()
    parts = line.split()
    mnemonic = parts[0].upper()
    if mnemonic not in MNEMONICS:
        return None
    opcode = MNEMONICS[mnemonic]
    op_info = OPCODES[opcode]
    bus_mask = bus_mask_from_str(op_info["bus"])
    depth = op_info["ring"]

    dst = parse_register(parts[1]) if len(parts) > 1 else 0
    src1 = parse_register(parts[2]) if len(parts) > 2 else 0
    src2 = parse_register(parts[3]) if len(parts) > 3 else 0

    # For jumps and immediates, use dst as imm
    imm = 0
    if mnemonic in ("JMP", "JEQ", "JNE", "JGT", "RSN", "INT"):
        imm = dst
        dst = 0

    return encode(opcode, bus_mask, depth, dst, src1, src2, imm)


def assemble_file(path):
    """Assemble a .asm file to list of 64-bit words."""
    words = []
    with open(path, "r") as f:
        for line in f:
            word = assemble_line(line)
            if word is not None:
                words.append(word)
    return words


def assemble_text(text):
    """Assemble text string to list of 64-bit words."""
    words = []
    for line in text.split("\n"):
        word = assemble_line(line)
        if word is not None:
            words.append(word)
    return words
