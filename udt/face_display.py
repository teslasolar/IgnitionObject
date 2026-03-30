# face_display.py - Face 1: Display Palette
# The retina. Read-only projections of data.
# Jython 2.7 | Konomi Standard

from udt.base_face import BaseFace

class DisplayFace(BaseFace):
    FACE_ID = 1
    PALETTE_NAME = "display"
    DESCRIPTION = "Components that SHOW information"

    def _init_components(self):
        self.components = [
            {
                "type": "ia.display.label",
                "name": "Label",
                "desc": "Text display bound to tag value",
                "tag_path": self.tag_path,
                "isa101_color": "#808080",
                "read_only": True,
            },
            {
                "type": "ia.display.led",
                "name": "LED Display",
                "desc": "Numeric LED readout",
                "tag_path": self.tag_path,
                "isa101_color": "#808080",
                "read_only": True,
            },
            {
                "type": "ia.display.linearscale",
                "name": "Linear Scale",
                "desc": "Tick marks with current value",
                "tag_path": self.tag_path,
                "isa101_color": "#808080",
                "read_only": True,
            },
            {
                "type": "ia.display.sparkline",
                "name": "Sparkline",
                "desc": "Inline trend micro-chart",
                "tag_path": self.tag_path,
                "isa101_color": "#808080",
                "read_only": True,
            },
            {
                "type": "ia.display.cylinder",
                "name": "Cylinder",
                "desc": "3D tank level visualization",
                "tag_path": self.tag_path,
                "isa101_color": "#808080",
                "read_only": True,
            },
        ]
