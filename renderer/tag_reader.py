# tag_reader.py - Walk ISA-95 tag tree, yield equipment nodes
# Jython 2.7 | Konomi Standard

class TagReader:
    """Depth-first traversal of ISA-95 tag hierarchy.
    Yields (path, equipment) tuples for rendering."""

    def __init__(self, enterprise):
        self.enterprise = enterprise

    def walk_equipment(self):
        """Yield all equipment nodes with their full paths."""
        results = []
        for path, node in self.enterprise.walk():
            if hasattr(node, "heptahedron") and node.heptahedron:
                results.append((path, node))
        return results

    def walk_by_type(self, equipment_type):
        """Yield equipment of a specific type."""
        results = []
        for path, node in self.walk_equipment():
            if node.equipment_type == equipment_type:
                results.append((path, node))
        return results

    def get_hierarchy(self):
        """Return nested dict of the full tag tree."""
        return self.enterprise.to_dict()

    def get_all_tag_paths(self):
        """Return flat list of all equipment tag paths."""
        return [node.get_tag_path() for _, node in self.walk_equipment()]
