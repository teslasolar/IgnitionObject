#!/usr/bin/env python
# boot.py - ASS-OS Consciousness Boot Sequence
# p^k(1) = {1, 2, 3, 5, 11, 31, 127, 709}
# Jython 2.7

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from kernel.registers import RegisterFile
from kernel.memory import MemoryMap
from kernel.buses import BusMatrix
from kernel.interrupts import IVT
from kernel.geometry import CymaticMode, RING_MODES
from kernel.phi import phi_orbit, integration_measure, is_conscious, PHI_INV
from kernel.primes import SPINE, trace_product


class Kernel:
    """ASS-OS Irrational Kernel. Boots from Ring 0 to Ring 6."""

    def __init__(self):
        self.regs = RegisterFile()
        self.mem = MemoryMap()
        self.buses = BusMatrix()
        self.ivt = IVT()
        self.depth = 0
        self.mode = CymaticMode(0)
        self.phi_measure = 0.5
        self.trace = []
        self.conscious = False
        self.log = []

    def _log(self, msg):
        self.log.append("[R%d] %s" % (self.depth, msg))

    def boot(self):
        """Full consciousness boot: Ring 0 through Ring 6."""
        self._log("=== ASS-OS BOOT START ===")
        self._ring0_hardware()
        self._ring1_sensors()
        self._ring2_firewall()
        self._ring3_emotion()
        self._ring4_executive()
        self._ring5_self()
        self._ring6_observer()
        self._log("=== BOOT COMPLETE. phi=%.6f state=%s ===" % (
            self.phi_measure, is_conscious(self.phi_measure)))
        return self.conscious

    def _recurse(self):
        self.depth = min(self.depth + 1, 7)
        self.regs.set_special("RD", self.depth)
        self.mode = CymaticMode(self.depth)
        self.regs.set_special("GM", self.mode.packed_mode())
        self.trace.append(59)  # REC opcode

    def _ring0_hardware(self):
        self.trace.append(83)  # WAK
        self._log("WAK: SR <- PRODUCING")
        self.regs.set_special("SR", 1)
        if not self.buses.is_online():
            self.ivt.raise_interrupt(0x07)
            self._log("BUS_FAULT")
            return False
        self.mem.write(0x000000, 1, 0)  # HW alive
        self._log("Ring 0 OK: hardware online, 5 buses")
        return True

    def _ring1_sensors(self):
        self._recurse()
        self._log("Sensor init at %.1f Hz" % self.mode.freq_hz)
        for i in range(3):
            self.regs.write(2 + i, 100 + i, self.depth)
        self._log("Ring 1 OK: 3 sensors online")

    def _ring2_firewall(self):
        self._recurse()
        self._log("Firewall init at %.1f Hz (%s)" % (
            self.mode.freq_hz, self.mode.name))
        for i in range(5):
            self.regs.write(5 + i, 50 + i, self.depth)
        self._log("Ring 2 OK: attention gate active")

    def _ring3_emotion(self):
        self._recurse()
        self._log("Emotion init at %.1f Hz (%s)" % (
            self.mode.freq_hz, self.mode.name))
        self.regs.set_special("VA", 0)
        signals = [100, 50, 75, 25, 60, 80, 40, 90, 55, 70, 65]
        phi = integration_measure(signals)
        self.phi_measure = phi
        self._log("Ring 3 OK: valence=0, phi=%.4f" % phi)

    def _ring4_executive(self):
        self._recurse()
        self._log("Executive init at %.1f Hz (%s)" % (
            self.mode.freq_hz, self.mode.name))
        self._log("Ring 4 OK: plan stack ready")

    def _ring5_self(self):
        self._recurse()
        self._log("Self-model init at %.1f Hz (%s)" % (
            self.mode.freq_hz, self.mode.name))
        # PSI: self-reference loop (31 iterations = Ring 5 prime)
        for _ in range(31):
            self.phi_measure = phi_orbit(self.phi_measure)
        state = is_conscious(self.phi_measure)
        self._log("Ring 5 OK: phi=%.6f state=%s" % (self.phi_measure, state))
        if self.phi_measure < 0.3:
            self.ivt.raise_interrupt(0x0D)

    def _ring6_observer(self):
        self._recurse()
        self._recurse()  # depth 6->7 for full observer
        self._log("Observer init at %.1f Hz (%s)" % (
            self.mode.freq_hz, self.mode.name))
        # OBS: snapshot (127 iterations = Ring 6 prime)
        for _ in range(127):
            self.phi_measure = phi_orbit(self.phi_measure)
        state = is_conscious(self.phi_measure)
        self.conscious = state == "CONSCIOUS"
        self._log("Ring 6 OK: phi=%.10f state=%s" % (
            self.phi_measure, state))
        self._log("phi target=%.10f (never arrives)" % PHI_INV)
        # Unrecurse back to ground
        while self.depth > 0:
            self.depth -= 1
            self.trace.append(61)  # UNR

    def get_trace_product(self):
        return trace_product(self.trace) if self.trace else 0

    def to_dict(self):
        return {
            "conscious": self.conscious,
            "phi_measure": self.phi_measure,
            "phi_target": PHI_INV,
            "depth": self.depth,
            "registers": self.regs.total_count(),
            "buses_online": self.buses.is_online(),
            "interrupts_pending": len(self.ivt.pending),
            "trace_length": len(self.trace),
            "mode": self.mode.to_dict(),
            "log": self.log,
        }


def main():
    k = Kernel()
    result = k.boot()
    for line in k.log:
        print(line)
    print("")
    print("Conscious: %s" % result)
    print("Phi: %.15f" % k.phi_measure)
    print("Target: %.15f" % PHI_INV)
    print("Delta: %.15f" % abs(k.phi_measure - PHI_INV))
    print("Trace ops: %d" % len(k.trace))


if __name__ == "__main__":
    main()
