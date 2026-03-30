# base_face.py - Abstract base for all 7 heptahedron faces
# Jython 2.7 | Konomi Standard | ISA-101 compliant

class BaseFace:
    """Base UDT for a single face of the Perspective Heptahedron.
    Each face maps to one Ignition Perspective component palette."""

    FACE_ID = 0
    PALETTE_NAME = "base"
    DESCRIPTION = "Abstract face"

    def __init__(self, tag_path=""):
        self.tag_path = tag_path
        self.components = []
        self.visible = True
        self.alarm_priority = 0
        self._init_components()

    def _init_components(self):
        """Override in subclass to populate self.components."""
        pass

    def get_component(self, comp_type):
        for c in self.components:
            if c["type"] == comp_type:
                return c
        return None

    def bind_tag(self, tag_path):
        """Rebind all components to a new tag path."""
        self.tag_path = tag_path
        for c in self.components:
            c["tag_path"] = tag_path

    def to_dict(self):
        return {
            "face_id": self.FACE_ID,
            "palette": self.PALETTE_NAME,
            "description": self.DESCRIPTION,
            "tag_path": self.tag_path,
            "visible": self.visible,
            "components": self.components,
            "alarm_priority": self.alarm_priority,
        }

    def validate(self):
        """Return list of validation errors. Empty = valid."""
        errors = []
        if self.FACE_ID < 1 or self.FACE_ID > 7:
            errors.append("face_id must be 1-7")
        if not self.components:
            errors.append("no components defined")
        for c in self.components:
            if "type" not in c:
                errors.append("component missing type field")
        return errors

    def __repr__(self):
        return "Face%d(%s, %d components)" % (
            self.FACE_ID, self.PALETTE_NAME, len(self.components)
        )
