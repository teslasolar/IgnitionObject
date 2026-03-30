# geometry.py - Cymatic kernel geometry (Chladni modes)
# Each ring vibrates at prime-derived frequency.
# Jython 2.7

import math
from kernel.primes import SPINE

# Schumann resonance - Earth's EM fundamental
BASE_FREQ_HZ = 7.83

# Ring mode definitions
# freq = BASE_FREQ * p^k(1)^1.5
RING_MODES = []
for k in range(8):
    p = SPINE[k]
    freq = BASE_FREQ_HZ * (p ** 1.5) if p > 0 else 0.0
    RING_MODES.append({
        "ring": k,
        "prime": p,
        "freq_hz": round(freq, 1),
    })

# Chladni mode shapes per ring
CHLADNI = {
    0: {"m": 0, "n": 0, "name": "Point",              "nodal_lines": 0,  "symmetry": "inf"},
    1: {"m": 1, "n": 0, "name": "Line/Dipole",        "nodal_lines": 1,  "symmetry": 2},
    2: {"m": 1, "n": 1, "name": "Triangle/X-pattern",  "nodal_lines": 2,  "symmetry": 4},
    3: {"m": 2, "n": 1, "name": "Pentagon/Star",       "nodal_lines": 3,  "symmetry": 8},
    4: {"m": 3, "n": 1, "name": "Hendecagon/Complex",  "nodal_lines": 4,  "symmetry": 12},
    5: {"m": 5, "n": 2, "name": "31-gon/Rose",        "nodal_lines": 7,  "symmetry": 40},
    6: {"m": 11,"n": 3, "name": "Mersenne/Mandala",   "nodal_lines": 14, "symmetry": 132},
    7: {"m": 26,"n": 5, "name": "709-gon/Observer",   "nodal_lines": 31, "symmetry": 520},
}

# Merge into RING_MODES
for k in range(8):
    RING_MODES[k].update(CHLADNI[k])


class CymaticMode:
    """A single Chladni vibrational mode for kernel scheduling."""

    def __init__(self, ring):
        self.ring = ring
        mode = RING_MODES[min(ring, 7)]
        self.m = mode["m"]
        self.n = mode["n"]
        self.freq_hz = mode["freq_hz"]
        self.name = mode["name"]
        self.nodal_lines = mode["nodal_lines"]
        self.symmetry = mode["symmetry"]
        self.prime = mode["prime"]

    def antinodal_regions(self):
        """Number of active compute zones."""
        return self.prime

    def channels(self):
        """Number of bus communication channels (nodal lines)."""
        return self.nodal_lines

    def is_harmonic_with(self, other):
        """Check if two rings are harmonically coupled."""
        if self.freq_hz == 0 or other.freq_hz == 0:
            return False
        ratio = max(self.freq_hz, other.freq_hz) / min(self.freq_hz, other.freq_hz)
        # Harmonic if ratio is close to an integer
        return abs(ratio - round(ratio)) < 0.15

    def packed_mode(self):
        """Pack (m,n) into 16-bit GM register value."""
        return (self.m << 8) | self.n

    def to_dict(self):
        return {
            "ring": self.ring, "m": self.m, "n": self.n,
            "freq_hz": self.freq_hz, "name": self.name,
            "nodal_lines": self.nodal_lines,
            "symmetry": self.symmetry, "prime": self.prime,
            "antinodal_regions": self.antinodal_regions(),
        }
