# face_input.py - Face 2: Input Palette
# The hands. Every input is a WRITE command.
# Jython 2.7 | Konomi Standard

from udt.base_face import BaseFace

class InputFace(BaseFace):
    FACE_ID = 2
    PALETTE_NAME = "input"
    DESCRIPTION = "Components that RECEIVE user action"

    def _init_components(self):
        self.components = [
            {
                "type": "ia.input.numeric",
                "name": "Numeric Entry",
                "desc": "Enter setpoint value",
                "tag_path": self.tag_path,
                "write_requires_confirm": True,
                "interlock_check": True,
            },
            {
                "type": "ia.input.toggle-switch",
                "name": "Toggle Switch",
                "desc": "Binary on/off control",
                "tag_path": self.tag_path,
                "write_requires_confirm": True,
                "interlock_check": True,
            },
            {
                "type": "ia.input.dropdown",
                "name": "Dropdown Select",
                "desc": "Select from enumerated list",
                "tag_path": self.tag_path,
                "write_requires_confirm": False,
                "interlock_check": False,
            },
            {
                "type": "ia.input.slider",
                "name": "Slider",
                "desc": "Drag to set analog value",
                "tag_path": self.tag_path,
                "write_requires_confirm": True,
                "interlock_check": True,
            },
            {
                "type": "ia.input.button",
                "name": "Command Button",
                "desc": "Click to execute action",
                "tag_path": self.tag_path,
                "write_requires_confirm": True,
                "interlock_check": True,
            },
        ]
