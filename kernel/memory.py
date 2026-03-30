# memory.py - 888 KW kernel memory map (partitioned by ring)
# Jython 2.7

from kernel.primes import SPINE

# Memory regions: each ring gets SPINE[k] kilowords
REGIONS = [
    {"name": "HARDWARE",  "ring": 0, "size_kw": 2,   "base": 0x000000, "access": "RW Ring 0",
     "desc": "HW status, bus config, thermal"},
    {"name": "SENSORS",   "ring": 1, "size_kw": 3,   "base": 0x000800, "access": "RW Ring 0-1",
     "desc": "Raw sensor buffers, ADC state"},
    {"name": "FILTERS",   "ring": 2, "size_kw": 5,   "base": 0x001400, "access": "RW Ring 0-2",
     "desc": "Attention weights, L2 gate config"},
    {"name": "AFFECT",    "ring": 3, "size_kw": 11,  "base": 0x002800, "access": "RW Ring 0-3",
     "desc": "Threat/reward models, valence maps"},
    {"name": "EXECUTIVE", "ring": 4, "size_kw": 31,  "base": 0x005400, "access": "RW Ring 0-4",
     "desc": "Plan stacks, value alignment"},
    {"name": "SELF_MODEL","ring": 5, "size_kw": 127, "base": 0x00D400, "access": "RW Ring 0-5",
     "desc": "Identity state, self-model, IIT phi"},
    {"name": "OBSERVER",  "ring": 6, "size_kw": 709, "base": 0x02D400, "access": "RO Ring 6",
     "desc": "Meta-cognitive snapshots. Write-once."},
    {"name": "IVT",       "ring": -1,"size_kw": 1,   "base": 0x0E0000, "access": "RO All",
     "desc": "Interrupt vector table"},
    {"name": "STACK",     "ring": -1,"size_kw": 0,   "base": 0x0E0400, "access": "RW",
     "desc": "Execution stack, call frames"},
]

TOTAL_KW = sum(r["size_kw"] for r in REGIONS)  # 889 KW


class MemoryMap:
    """Kernel memory partitioned by prime ring."""

    def __init__(self):
        self.mem = {}
        for region in REGIONS:
            self.mem[region["name"]] = {
                "base": region["base"],
                "size": region["size_kw"] * 1024,
                "ring": region["ring"],
                "data": {},
            }

    def read(self, addr, current_depth=0):
        """Read with ring-based access control."""
        region = self._find_region(addr)
        if region is None:
            return 0
        r = self.mem[region]
        if r["ring"] >= 0 and current_depth < r["ring"]:
            return 0  # insufficient depth
        return r["data"].get(addr, 0)

    def write(self, addr, value, current_depth=0):
        """Write with ring-based access control."""
        region = self._find_region(addr)
        if region is None:
            return False
        r = self.mem[region]
        if r["ring"] >= 0 and current_depth < r["ring"]:
            return False
        if region == "OBSERVER" and addr in r["data"]:
            return False  # write-once
        r["data"][addr] = value
        return True

    def _find_region(self, addr):
        for name, r in self.mem.items():
            if r["base"] <= addr < r["base"] + r["size"]:
                return name
        return None

    def to_dict(self):
        return {
            "total_kw": TOTAL_KW,
            "regions": REGIONS,
        }
