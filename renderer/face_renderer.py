# face_renderer.py - Render a single face to HTML fragment
# ISA-101 colors | Konomi Standard

from udt.konomi import ISA101_COLORS, FACE_NAMES, ALARM_PRIORITIES

FACE_CARD_TPL = """<div class="face-card face-{face_id}" style="border-left:4px solid {color}">
  <h3>{icon} Face {face_id}: {name}</h3>
  <p class="face-desc">{desc}</p>
  <div class="components">{comp_html}</div>
</div>"""

COMP_TPL = """<div class="component">
  <code>{type}</code>
  <span class="comp-name">{name}</span>
  <span class="comp-desc">{desc}</span>
</div>"""

FACE_ICONS = {
    1: "&#128065;",  # eye
    2: "&#9995;",    # hand
    3: "&#128200;",  # chart
    4: "&#9634;",    # square
    5: "&#128694;",  # walking
    6: "&#128257;",  # mirror
    7: "&#9881;",    # gear
}

FACE_COLORS = {
    1: "#00AA00", 2: "#FF6600", 3: "#FFCC00",
    4: "#808080", 5: "#0066CC", 6: "#00CCCC",
    7: "#CC0000",
}


class FaceRenderer:
    """Render a single BaseFace to an HTML card fragment."""

    def render(self, face):
        comp_parts = []
        for c in face.components:
            comp_parts.append(COMP_TPL.format(
                type=c.get("type", ""),
                name=c.get("name", ""),
                desc=c.get("desc", ""),
            ))
        comp_html = "\n".join(comp_parts)

        return FACE_CARD_TPL.format(
            face_id=face.FACE_ID,
            color=FACE_COLORS.get(face.FACE_ID, "#808080"),
            icon=FACE_ICONS.get(face.FACE_ID, ""),
            name=face.PALETTE_NAME.upper(),
            desc=face.DESCRIPTION,
            comp_html=comp_html,
        )
