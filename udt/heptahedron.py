# heptahedron.py - The 7-faced solid
# 7 palettes. 7 faces. 1 solid. Infinite views.
# Jython 2.7 | Konomi Standard

from udt.face_display import DisplayFace
from udt.face_input import InputFace
from udt.face_chart import ChartFace
from udt.face_container import ContainerFace
from udt.face_navigation import NavigationFace
from udt.face_embedding import EmbeddingFace
from udt.face_symbol import SymbolFace

# View type -> visible face IDs
VIEW_TYPES = {
    "site_overview":       [1, 4, 5, 6],
    "area_view":           [1, 3, 4, 5, 6, 7],
    "unit_detail":         [1, 2, 3, 6],
    "equipment_faceplate": [1, 2, 7],
    "alarm_summary":       [1, 3, 4],
    "dashboard":           [1, 3, 4, 6],
    "mobile":              [1, 2, 4, 5],
}

FACE_CLASSES = [
    DisplayFace, InputFace, ChartFace, ContainerFace,
    NavigationFace, EmbeddingFace, SymbolFace,
]


class Heptahedron:
    """The complete 7-faced solid. Each face is one palette."""

    def __init__(self, tag_path=""):
        self.tag_path = tag_path
        self.faces = {}
        for cls in FACE_CLASSES:
            face = cls(tag_path)
            self.faces[face.FACE_ID] = face

    def get_face(self, face_id):
        return self.faces.get(face_id)

    def all_faces(self):
        return sorted(self.faces.values(), key=lambda f: f.FACE_ID)

    def rotate(self, view_type):
        """Return faces visible at this rotation angle."""
        ids = VIEW_TYPES.get(view_type, [1])
        for fid, face in self.faces.items():
            face.visible = fid in ids
        return [self.faces[i] for i in ids if i in self.faces]

    def bind_tag(self, tag_path):
        self.tag_path = tag_path
        for face in self.faces.values():
            face.bind_tag(tag_path)

    def to_dict(self):
        return {
            "tag_path": self.tag_path,
            "faces": {fid: f.to_dict() for fid, f in self.faces.items()},
            "view_types": VIEW_TYPES,
        }

    def validate(self):
        errors = []
        if len(self.faces) != 7:
            errors.append("Expected 7 faces, got %d" % len(self.faces))
        for face in self.faces.values():
            errors.extend(face.validate())
        return errors

    def __repr__(self):
        return "Heptahedron(%s, 7 faces)" % self.tag_path
