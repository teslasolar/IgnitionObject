# face_container.py - Face 4: Container Palette
# The skeleton. Invisible but structural.
# Jython 2.7 | Konomi Standard

from udt.base_face import BaseFace

class ContainerFace(BaseFace):
    FACE_ID = 4
    PALETTE_NAME = "container"
    DESCRIPTION = "Components that ARRANGE other components"

    def _init_components(self):
        self.components = [
            {
                "type": "ia.container.flex",
                "name": "Flex Container",
                "desc": "THE universal layout - column or row",
                "tag_path": self.tag_path,
                "direction": "column",
                "wrap": False,
            },
            {
                "type": "ia.container.column",
                "name": "Column",
                "desc": "Vertical stack shorthand",
                "tag_path": self.tag_path,
                "direction": "column",
                "wrap": False,
            },
            {
                "type": "ia.container.tab",
                "name": "Tab Container",
                "desc": "Tabbed pages for aspects",
                "tag_path": self.tag_path,
                "direction": "horizontal",
                "wrap": False,
            },
            {
                "type": "ia.container.breakpoint",
                "name": "Breakpoint",
                "desc": "Responsive breakpoints",
                "tag_path": self.tag_path,
                "direction": "responsive",
                "wrap": True,
            },
            {
                "type": "ia.container.split",
                "name": "Split Pane",
                "desc": "Resizable split view",
                "tag_path": self.tag_path,
                "direction": "horizontal",
                "wrap": False,
            },
        ]
