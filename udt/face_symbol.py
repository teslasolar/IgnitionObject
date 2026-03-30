# face_symbol.py - Face 7: Symbol Palette
# The thing itself. Where the map meets the territory.
# Jython 2.7 | Konomi Standard

from udt.base_face import BaseFace

class SymbolFace(BaseFace):
    FACE_ID = 7
    PALETTE_NAME = "symbol"
    DESCRIPTION = "Pre-built HMI components that ARE process objects"

    def _init_components(self):
        tp = self.tag_path
        self.components = [
            {
                "type": "ia.symbol.valve",
                "name": "Valve",
                "desc": "Open/close/transit/fault states",
                "tag_path": tp,
                "states": {
                    "open": tp + "/Open_FB",
                    "closed": tp + "/Close_FB",
                    "fault": tp + "/Fault",
                },
            },
            {
                "type": "ia.symbol.motor",
                "name": "Motor",
                "desc": "Run/stop/fault with speed",
                "tag_path": tp,
                "states": {
                    "running": tp + "/Run_FB",
                    "stopped": tp + "/Stop_FB",
                    "fault": tp + "/Fault",
                },
            },
            {
                "type": "ia.symbol.pump",
                "name": "Pump",
                "desc": "Flow/speed/fault indication",
                "tag_path": tp,
                "states": {
                    "running": tp + "/Run_FB",
                    "fault": tp + "/Fault",
                },
            },
            {
                "type": "ia.symbol.vessel",
                "name": "Vessel",
                "desc": "Tank with level indication",
                "tag_path": tp,
                "states": {
                    "level": tp + "/Level",
                    "high": tp + "/Level_HH",
                },
            },
            {
                "type": "ia.symbol.sensor",
                "name": "Sensor",
                "desc": "Instrument with value/alarm",
                "tag_path": tp,
                "states": {
                    "value": tp + "/PV",
                    "alarm": tp + "/Alarm",
                },
            },
        ]
