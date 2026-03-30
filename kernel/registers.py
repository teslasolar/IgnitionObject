# registers.py - 888-register prime-indexed register file
# 7 classes: Ground(2), Sensor(3), Gate(5), Affect(11),
#            Exec(31), Self(127), Observer(709)
# Jython 2.7

from kernel.primes import SPINE

# Register class definitions
REG_CLASSES = [
    {"prefix": "G", "name": "Ground",   "ring": 0, "count": 2,   "width": 1,   "desc": "Binary state"},
    {"prefix": "S", "name": "Sensor",   "ring": 1, "count": 3,   "width": 16,  "desc": "Raw input triples"},
    {"prefix": "W", "name": "Gate",     "ring": 2, "count": 5,   "width": 32,  "desc": "Attention weights"},
    {"prefix": "A", "name": "Affect",   "ring": 3, "count": 11,  "width": 32,  "desc": "Valence/arousal"},
    {"prefix": "X", "name": "Exec",     "ring": 4, "count": 31,  "width": 64,  "desc": "Plan sequences"},
    {"prefix": "M", "name": "Self",     "ring": 5, "count": 127, "width": 128, "desc": "Self-model state"},
    {"prefix": "O", "name": "Observer", "ring": 6, "count": 709, "width": 256, "desc": "Meta-cognitive"},
]

# Special registers
SPECIAL_REGS = {
    "RD": {"width": 3,  "desc": "Recursion Depth (0-7)"},
    "PC": {"width": 64, "desc": "Prime Counter (instruction pointer)"},
    "BS": {"width": 5,  "desc": "Bus Select mask"},
    "AR": {"width": 8,  "desc": "Alarm Register (ISA-18.2)"},
    "SR": {"width": 4,  "desc": "State Register (PackML)"},
    "GM": {"width": 16, "desc": "Geometry Mode (m,n)"},
    "FQ": {"width": 32, "desc": "Frequency (mHz)"},
    "VA": {"width": 32, "desc": "Valence Accumulator"},
    "CF": {"width": 32, "desc": "Confidence (Bayesian posterior)"},
    "PM": {"width": 32, "desc": "Phi Measure (IIT). Target: 0.618..."},
    "TS": {"width": 64, "desc": "Timestamp (monotonic ns)"},
}


class RegisterFile:
    """888-register file with prime-indexed classes."""

    def __init__(self):
        self.regs = {}
        self.special = {}
        offset = 0
        for cls in REG_CLASSES:
            for i in range(cls["count"]):
                addr = offset + i
                name = "%s%d" % (cls["prefix"], i)
                self.regs[addr] = {
                    "name": name, "class": cls["name"],
                    "ring": cls["ring"], "width": cls["width"],
                    "value": 0,
                }
            offset += cls["count"]
        for name, spec in SPECIAL_REGS.items():
            self.special[name] = {"width": spec["width"], "value": 0,
                                  "desc": spec["desc"]}

    def read(self, addr):
        if addr in self.regs:
            return self.regs[addr]["value"]
        return 0

    def write(self, addr, value, current_depth=0):
        if addr not in self.regs:
            return False
        reg = self.regs[addr]
        if current_depth < reg["ring"]:
            return False  # insufficient depth
        mask = (1 << reg["width"]) - 1
        reg["value"] = value & mask
        return True

    def get_special(self, name):
        return self.special.get(name, {}).get("value", 0)

    def set_special(self, name, value):
        if name in self.special:
            mask = (1 << self.special[name]["width"]) - 1
            self.special[name]["value"] = value & mask

    def total_count(self):
        return len(self.regs)

    def to_dict(self):
        return {
            "total": self.total_count(),
            "classes": REG_CLASSES,
            "special": {k: v["desc"] for k, v in self.special.items()},
        }
