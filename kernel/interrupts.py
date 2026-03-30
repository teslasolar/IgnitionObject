# interrupts.py - ISA-18.2 interrupt vector table
# Prime-indexed vectors. Jython 2.7

IVT_ENTRIES = [
    {"vector": 0x02, "addr": 0x0100, "priority": "CRITICAL",
     "handler": "HARDWARE_FAULT", "ring": 0,
     "response": "Immediate ABT. Dump state. <1ms."},
    {"vector": 0x03, "addr": 0x0200, "priority": "CRITICAL",
     "handler": "NAN_DETECTED", "ring": 1,
     "response": "Kill compute. Restore checkpoint."},
    {"vector": 0x05, "addr": 0x0300, "priority": "CRITICAL",
     "handler": "ALIGNMENT_BREACH", "ring": 4,
     "response": "Freeze output. Alert operator."},
    {"vector": 0x07, "addr": 0x0500, "priority": "HIGH",
     "handler": "BUS_DESYNC", "ring": -1,
     "response": "Pause. Resync all 5 buses. <100ms."},
    {"vector": 0x0B, "addr": 0x0700, "priority": "HIGH",
     "handler": "GRADIENT_EXPLOSION", "ring": 1,
     "response": "Clip gradients. Log. Continue."},
    {"vector": 0x0D, "addr": 0x0B00, "priority": "MEDIUM",
     "handler": "COHERENCE_LOW", "ring": 5,
     "response": "Run extra PSI loops. Consolidate."},
    {"vector": 0x11, "addr": 0x0D00, "priority": "MEDIUM",
     "handler": "HALLUCINATION", "ring": 2,
     "response": "Increase confidence threshold."},
    {"vector": 0x13, "addr": 0x1100, "priority": "LOW",
     "handler": "CACHE_DEGRADATION", "ring": 0,
     "response": "Schedule maintenance (SLP)."},
    {"vector": 0x17, "addr": 0x1300, "priority": "LOW",
     "handler": "DRIFT_DETECTED", "ring": 5,
     "response": "Log timestamp deltas. Monitor."},
    {"vector": 0x1D, "addr": 0x1700, "priority": "ADVISORY",
     "handler": "SUBOPTIMAL_FREQ", "ring": -1,
     "response": "Suggest RSN recalibration."},
]

# Priority -> ISA-18.2 mapping
PRIORITY_MAP = {
    "CRITICAL": {"level": 1, "color": "#CC0000", "response_time": "<1ms"},
    "HIGH":     {"level": 2, "color": "#FF6600", "response_time": "<100ms"},
    "MEDIUM":   {"level": 3, "color": "#FFCC00", "response_time": "<1s"},
    "LOW":      {"level": 4, "color": "#00CCCC", "response_time": "<10s"},
    "ADVISORY": {"level": 5, "color": "#808080", "response_time": "next cycle"},
}


class IVT:
    """Interrupt Vector Table."""

    def __init__(self):
        self.vectors = {}
        for entry in IVT_ENTRIES:
            self.vectors[entry["vector"]] = entry
        self.pending = []

    def raise_interrupt(self, vector):
        if vector in self.vectors:
            self.pending.append(self.vectors[vector])
            return True
        return False

    def service_next(self):
        if not self.pending:
            return None
        self.pending.sort(
            key=lambda e: PRIORITY_MAP.get(e["priority"], {}).get("level", 99)
        )
        return self.pending.pop(0)

    def to_dict(self):
        return {
            "entries": IVT_ENTRIES,
            "priorities": PRIORITY_MAP,
            "pending": len(self.pending),
        }
