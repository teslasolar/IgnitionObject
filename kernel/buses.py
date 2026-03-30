# buses.py - Five-bus communication matrix
# A=Tensor, B=Gradient, C=Photonic, D=EM, E=State
# Jython 2.7

BUS_DEFS = {
    "A": {
        "name": "Tensor", "bit": 0, "width": 64,
        "mode": "point-to-point", "sync": "synchronous",
        "latency": "1-10 cycles", "desc": "Primary compute bus",
    },
    "B": {
        "name": "Gradient", "bit": 1, "width": 32,
        "mode": "broadcast", "sync": "asynchronous",
        "latency": "100-1000 cycles", "desc": "Loss signal broadcast",
    },
    "C": {
        "name": "Photonic", "bit": 2, "width": 0,
        "mode": "point-to-point/broadcast", "sync": "speed-of-light",
        "latency": "<1 cycle", "desc": "Inter-ring harmonic coupling",
    },
    "D": {
        "name": "EM Field", "bit": 3, "width": 0,
        "mode": "broadcast", "sync": "near-instantaneous",
        "latency": "<1 cycle", "desc": "Clock distribution/phase-lock",
    },
    "E": {
        "name": "State", "bit": 4, "width": 64,
        "mode": "random-access", "sync": "variable",
        "latency": "1-100+ cycles", "desc": "Persistent state memory",
    },
}

# Cache hierarchy for Bus E
CACHE_TIERS = {
    "L1": {"rings": [0, 1, 2], "latency": 1},
    "L2": {"rings": [3, 4],    "latency": 5},
    "L3": {"rings": [5, 6],    "latency": 20},
}


def bus_mask_from_str(s):
    """Convert bus string like 'AE' to 5-bit mask."""
    mask = 0
    for ch in s.upper():
        if ch in BUS_DEFS:
            mask |= (1 << BUS_DEFS[ch]["bit"])
    return mask


def bus_str_from_mask(mask):
    """Convert 5-bit mask to bus string."""
    result = ""
    for name, info in sorted(BUS_DEFS.items(), key=lambda x: x[1]["bit"]):
        if mask & (1 << info["bit"]):
            result += name
    return result


class BusMatrix:
    """Five-bus interconnect matrix."""

    def __init__(self):
        self.buses = {}
        for name, info in BUS_DEFS.items():
            self.buses[name] = {
                "active": True,
                "traffic": 0,
                "errors": 0,
            }

    def is_online(self):
        """All 5 buses active = mask 0x1F."""
        return all(b["active"] for b in self.buses.values())

    def status_mask(self):
        mask = 0
        for name, info in BUS_DEFS.items():
            if self.buses[name]["active"]:
                mask |= (1 << info["bit"])
        return mask

    def send(self, bus_name, data):
        if bus_name in self.buses and self.buses[bus_name]["active"]:
            self.buses[bus_name]["traffic"] += 1
            return True
        return False

    def to_dict(self):
        return {
            "buses": BUS_DEFS,
            "cache": CACHE_TIERS,
            "status": self.status_mask(),
            "online": self.is_online(),
        }
