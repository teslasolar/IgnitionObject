# face_navigation.py - Face 5: Navigation Palette
# The legs. Rotates the heptahedron to new angles.
# Jython 2.7 | Konomi Standard

from udt.base_face import BaseFace

class NavigationFace(BaseFace):
    FACE_ID = 5
    PALETTE_NAME = "navigation"
    DESCRIPTION = "Components that MOVE between views"

    ISA95_NAV_MAP = {
        "L0_Site": "menu shows areas",
        "L1_Area": "breadcrumb shows path",
        "L2_Unit": "tabs show aspects",
        "L3_Equipment": "popup shows faceplate",
    }

    def _init_components(self):
        self.components = [
            {
                "type": "ia.navigation.menu",
                "name": "Menu Tree",
                "desc": "Hierarchical ISA-95 link list",
                "tag_path": self.tag_path,
                "nav_level": "L0_Site",
            },
            {
                "type": "ia.navigation.breadcrumb",
                "name": "Breadcrumb",
                "desc": "You-are-here trail",
                "tag_path": self.tag_path,
                "nav_level": "L1_Area",
            },
            {
                "type": "ia.navigation.tabstrip",
                "name": "Tab Strip",
                "desc": "Horizontal page switcher",
                "tag_path": self.tag_path,
                "nav_level": "L2_Unit",
            },
            {
                "type": "system.perspective.openPopup",
                "name": "Popup",
                "desc": "Modal faceplate view",
                "tag_path": self.tag_path,
                "nav_level": "L3_Equipment",
            },
            {
                "type": "system.perspective.openDock",
                "name": "Dock",
                "desc": "Persistent sidebar panel",
                "tag_path": self.tag_path,
                "nav_level": "L0_Site",
            },
        ]
