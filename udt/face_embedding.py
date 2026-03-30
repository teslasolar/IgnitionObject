# face_embedding.py - Face 6: Embedding Palette
# The mirror. Views inside views. Recursion IS reuse.
# Jython 2.7 | Konomi Standard

from udt.base_face import BaseFace

class EmbeddingFace(BaseFace):
    FACE_ID = 6
    PALETTE_NAME = "embedding"
    DESCRIPTION = "Views INSIDE views - recursive composition"

    def _init_components(self):
        self.components = [
            {
                "type": "ia.display.view",
                "name": "Embedded View",
                "desc": "THE embedded view component",
                "tag_path": self.tag_path,
                "view_path": "",
                "view_params": {"tagPath": self.tag_path},
            },
            {
                "type": "ia.display.flex-repeater",
                "name": "Flex Repeater",
                "desc": "N instances of same view",
                "tag_path": self.tag_path,
                "view_path": "",
                "view_params": {"tagPath": self.tag_path},
            },
            {
                "type": "popup",
                "name": "Popup View",
                "desc": "Modal embedded view",
                "tag_path": self.tag_path,
                "view_path": "",
                "view_params": {"tagPath": self.tag_path},
            },
            {
                "type": "docked-view",
                "name": "Docked View",
                "desc": "Persistent sidebar/header",
                "tag_path": self.tag_path,
                "view_path": "",
                "view_params": {"tagPath": self.tag_path},
            },
            {
                "type": "ia.display.iframe",
                "name": "IFrame",
                "desc": "External webpage embed",
                "tag_path": self.tag_path,
                "view_path": "",
                "view_params": {},
            },
        ]
