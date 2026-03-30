# konomi.py - Konomi Standard helpers
# Naming, colors, alarm priority per ISA-101/ISA-18.2
# Jython 2.7

# ISA-101 High Performance color palette
ISA101_COLORS = {
    "normal":     "#808080",
    "running":    "#00AA00",
    "stopped":    "#404040",
    "warning":    "#FFCC00",
    "alarm":      "#CC0000",
    "fault":      "#CC0000",
    "maintenance":"#0066CC",
    "disabled":   "#808080",
    "manual":     "#FF6600",
    "transition": "#00CCCC",
}

# ISA-18.2 Alarm priorities
ALARM_PRIORITIES = {
    1: {"name": "Emergency", "color": "#CC0000", "response": "<1min"},
    2: {"name": "High",      "color": "#FF6600", "response": "<10min"},
    3: {"name": "Medium",    "color": "#FFCC00", "response": "<1hr"},
    4: {"name": "Low",       "color": "#00CCCC", "response": "Shift"},
}

# ISA-95 hierarchy levels
ISA95_LEVELS = [
    "Enterprise", "Site", "Area", "WorkCenter",
    "WorkUnit", "Equipment",
]

FACE_NAMES = {
    1: "Display",  2: "Input",      3: "Chart",
    4: "Container", 5: "Navigation", 6: "Embedding",
    7: "Symbol",
}


def standard_name(raw_name):
    """Convert raw name to Konomi standard: Area_Unit_Module_Point."""
    parts = raw_name.replace(" ", "_").replace("-", "_").split("/")
    return "_".join(p for p in parts if p)


def alarm_color(priority):
    """Return hex color for ISA-18.2 alarm priority 1-4."""
    p = ALARM_PRIORITIES.get(priority, ALARM_PRIORITIES[4])
    return p["color"]


def isa101_palette():
    """Return full ISA-101 color dict."""
    return dict(ISA101_COLORS)


def face_name(face_id):
    """Return human name for face 1-7."""
    return FACE_NAMES.get(face_id, "Unknown")
