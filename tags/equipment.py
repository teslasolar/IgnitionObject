# equipment.py - ISA-95 Equipment leaf node
# Contains one Heptahedron instance (7 faces bound to this asset)
# Jython 2.7 | Konomi Standard

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from udt.heptahedron import Heptahedron


class Equipment:
    """Leaf node. Physical asset with 7-face heptahedron."""

    def __init__(self, name, equipment_type="generic"):
        self.name = name
        self.equipment_type = equipment_type
        self.parent = None
        self.heptahedron = None

    def get_path(self):
        prefix = self.parent.get_path() + "/" if self.parent else ""
        return prefix + self.name

    def get_tag_path(self):
        """Full tag path with provider bracket."""
        path = self.get_path()
        provider = "default"
        node = self
        while node.parent is not None:
            node = node.parent
            if hasattr(node, "provider"):
                provider = node.provider
                break
        return "[%s]%s" % (provider, path)

    def init_heptahedron(self):
        """Create and bind the 7-face solid to this equipment."""
        self.heptahedron = Heptahedron(self.get_tag_path())
        return self.heptahedron

    def walk(self):
        yield (self.get_path(), self)

    def to_dict(self):
        d = {
            "type": "Equipment",
            "name": self.name,
            "equipment_type": self.equipment_type,
            "tag_path": self.get_tag_path(),
        }
        if self.heptahedron:
            d["heptahedron"] = self.heptahedron.to_dict()
        return d

    def __repr__(self):
        return "Equipment(%s, %s)" % (self.name, self.equipment_type)
