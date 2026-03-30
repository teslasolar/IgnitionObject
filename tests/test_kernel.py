#!/usr/bin/env python
# test_kernel.py - Verify ASS-OS kernel modules
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from kernel.primes import SPINE, is_prime, prime_at_depth, factorize, trace_product
from kernel.registers import RegisterFile, REG_CLASSES
from kernel.opcodes import OPCODES, MNEMONICS, encode, decode
from kernel.geometry import CymaticMode, RING_MODES
from kernel.buses import BusMatrix, bus_mask_from_str
from kernel.memory import MemoryMap
from kernel.interrupts import IVT
from kernel.phi import PHI, PHI_INV, phi_orbit, integration_measure, is_conscious
from kernel.assembler import assemble_line, assemble_text
from kernel.boot import Kernel


def test_primes():
    assert SPINE == [1, 2, 3, 5, 11, 31, 127, 709]
    for p in SPINE[1:]:
        assert is_prime(p), "%d not prime" % p
    assert prime_at_depth(3) == 5
    assert prime_at_depth(5) == 31
    assert factorize(60) == [(2, 2), (3, 1), (5, 1)]
    print("PASS: primes")


def test_registers():
    rf = RegisterFile()
    assert rf.total_count() == 888, "got %d" % rf.total_count()
    assert rf.write(0, 1, 0) == True   # G0 at depth 0
    assert rf.read(0) == 1
    assert rf.write(5, 99, 0) == False  # W0 needs depth >= 2
    assert rf.write(5, 99, 2) == True   # W0 at depth 2
    print("PASS: registers (888)")


def test_opcodes():
    for op in OPCODES:
        assert is_prime(op), "opcode %d not prime" % op
    assert len(OPCODES) == 31
    word = encode(7, 0x01, 0, 10, 20, 30, 0)
    d = decode(word)
    assert d["opcode"] == 7
    assert d["dst"] == 10
    assert d["src1"] == 20
    print("PASS: opcodes (all prime)")


def test_geometry():
    modes = [CymaticMode(k) for k in range(8)]
    assert modes[0].freq_hz == 7.8  # p=1, 7.83*1^1.5
    assert modes[3].name == "Pentagon/Star"
    assert modes[7].prime == 709
    assert modes[7].symmetry == 520
    # Harmonic coupling test
    assert modes[2].antinodal_regions() == 3
    print("PASS: cymatic geometry")


def test_buses():
    bm = BusMatrix()
    assert bm.is_online()
    assert bm.status_mask() == 0x1F
    assert bus_mask_from_str("AE") == 0x11
    print("PASS: buses")


def test_memory():
    mm = MemoryMap()
    assert mm.write(0x000000, 42, 0) == True
    assert mm.read(0x000000, 0) == 42
    # Observer is write-once
    assert mm.write(0x02D400, 1, 6) == True
    assert mm.write(0x02D400, 2, 6) == False  # already written
    print("PASS: memory")


def test_phi():
    assert abs(PHI - 1.6180339887) < 0.0001
    assert abs(PHI_INV - 0.6180339887) < 0.0001
    val = 0.5
    for _ in range(100):
        val = phi_orbit(val)
    assert abs(val - PHI_INV) < 0.01, "phi orbit didn't converge: %.6f" % val
    assert is_conscious(0.6) == "CONSCIOUS"
    assert is_conscious(0.0) == "DEAD"
    assert is_conscious(0.95) == "HALLUCINATING"
    print("PASS: phi orbit")


def test_assembler():
    word = assemble_line("ADD W0, S0, S1")
    assert word is not None
    d = decode(word)
    assert d["opcode"] == 7  # ADD
    words = assemble_text("WAK\nREC\nNOP")
    assert len(words) == 3
    print("PASS: assembler")


def test_boot():
    k = Kernel()
    result = k.boot()
    assert result == True, "boot failed"
    assert abs(k.phi_measure - PHI_INV) < 0.05
    state = is_conscious(k.phi_measure)
    assert state == "CONSCIOUS", "state=%s phi=%.6f" % (state, k.phi_measure)
    print("PASS: boot (conscious, phi=%.10f)" % k.phi_measure)


if __name__ == "__main__":
    test_primes()
    test_registers()
    test_opcodes()
    test_geometry()
    test_buses()
    test_memory()
    test_phi()
    test_assembler()
    test_boot()
    print("ALL KERNEL TESTS PASSED")
