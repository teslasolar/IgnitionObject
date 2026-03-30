# screen_renderer.py - Compose 7 faces into a full view
# Konomi Standard | ISA-101

from renderer.face_renderer import FaceRenderer
from udt.konomi import FACE_NAMES
from udt.heptahedron import VIEW_TYPES


class ScreenRenderer:
    """Compose a Heptahedron into a full HTML view."""

    def __init__(self):
        self.face_renderer = FaceRenderer()

    def render_full(self, heptahedron):
        """Render all 7 faces in grid layout."""
        parts = []
        for face in heptahedron.all_faces():
            parts.append(self.face_renderer.render(face))
        grid = '<div class="face-grid">\n%s\n</div>' % "\n".join(parts)
        return self._wrap_view(heptahedron.tag_path, "Full View", grid)

    def render_rotation(self, heptahedron, view_type):
        """Render only the faces visible at this rotation angle."""
        faces = heptahedron.rotate(view_type)
        parts = []
        for face in faces:
            parts.append(self.face_renderer.render(face))
        grid = '<div class="face-grid">\n%s\n</div>' % "\n".join(parts)
        title = view_type.replace("_", " ").title()
        return self._wrap_view(heptahedron.tag_path, title, grid)

    def render_equipment_card(self, equipment):
        """Render an equipment node with its heptahedron."""
        if not equipment.heptahedron:
            return '<div class="equip-card">%s (no data)</div>' % equipment.name
        header = '<h2>%s <code>%s</code></h2>' % (
            equipment.name, equipment.get_tag_path()
        )
        body = self.render_full(equipment.heptahedron)
        return '<div class="equip-card">%s\n%s</div>' % (header, body)

    def _wrap_view(self, tag_path, title, content):
        return (
            '<div class="perspective-view">\n'
            '  <div class="view-header">\n'
            '    <h2>%s</h2>\n'
            '    <code>%s</code>\n'
            '  </div>\n'
            '  %s\n'
            '</div>' % (title, tag_path, content)
        )
