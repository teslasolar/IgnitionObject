#!/usr/bin/env python
# html_writer.py - Write rendered HTML to docs/ for GitHub Pages
# Konomi Standard

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tags.instance_factory import build_tag_tree, DEMO_CONFIG
from renderer.tag_reader import TagReader
from renderer.screen_renderer import ScreenRenderer
from renderer.face_renderer import FaceRenderer
from udt.konomi import FACE_NAMES

DOCS_DIR = os.path.join(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))), "docs")
FACES_DIR = os.path.join(DOCS_DIR, "faces")


def read_template(name):
    tpl_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates")
    path = os.path.join(tpl_dir, name)
    with open(path, "r") as f:
        return f.read()


def write_file(path, content):
    d = os.path.dirname(path)
    if not os.path.exists(d):
        os.makedirs(d)
    with open(path, "w") as f:
        f.write(content)
    print("Wrote: %s" % path)


def build_index(enterprise, reader, screen):
    """Build the main index.html with compact summary."""
    base = read_template("base.html")
    # Compact equipment list instead of full cards
    rows = []
    for path, eq in reader.walk_equipment():
        rows.append(
            '<tr><td><code>%s</code></td><td>%s</td><td>%s</td>'
            '<td>7 faces</td></tr>'
            % (eq.get_tag_path(), eq.name, eq.equipment_type)
        )
    table = (
        '<h2>Equipment Hierarchy</h2>\n'
        '<table class="equip-table">\n'
        '<tr><th>Tag Path</th><th>Name</th><th>Type</th><th>Faces</th></tr>\n'
        '%s\n</table>' % "\n".join(rows)
    )
    # Show one reference heptahedron
    equip_list = reader.walk_equipment()
    ref_card = ""
    if equip_list:
        _, ref_eq = equip_list[0]
        ref_card = screen.render_equipment_card(ref_eq)
    content = table + "\n<h2>Reference Heptahedron</h2>\n" + ref_card
    nav = _build_nav(reader)
    html = base.replace("{{TITLE}}", "Perspective Heptahedron")
    html = html.replace("{{NAV}}", nav)
    html = html.replace("{{CONTENT}}", content)
    write_file(os.path.join(DOCS_DIR, "index.html"), html)


def build_face_pages(enterprise, reader):
    """Build one page per face."""
    base = read_template("base.html")
    fr = FaceRenderer()
    equip_list = reader.walk_equipment()
    if not equip_list:
        return
    _, ref_eq = equip_list[0]
    hepta = ref_eq.heptahedron
    for fid, face in hepta.faces.items():
        card = fr.render(face)
        fname = face.PALETTE_NAME + ".html"
        html = base.replace("{{TITLE}}", "Face %d: %s" % (fid, face.PALETTE_NAME.upper()))
        html = html.replace("{{NAV}}", _build_nav(reader, prefix="../"))
        html = html.replace("{{CONTENT}}", card)
        html = html.replace('href="style.css"', 'href="../style.css"')
        write_file(os.path.join(FACES_DIR, fname), html)


def _build_nav(reader, prefix=""):
    links = ['<a href="%sindex.html">Overview</a>' % prefix]
    for fid in sorted(FACE_NAMES.keys()):
        name = FACE_NAMES[fid]
        links.append('<a href="%sfaces/%s.html">%d: %s</a>' % (
            prefix, name.lower(), fid, name))
    links.append('<a href="%sapi/index.html">API</a>' % prefix)
    links.append('<a href="%sviews/equipment_faceplate/index.html">Views</a>' % prefix)
    return '<nav class="hept-nav">\n%s\n</nav>' % "\n".join(links)


def main():
    enterprise = build_tag_tree(DEMO_CONFIG)
    reader = TagReader(enterprise)
    screen = ScreenRenderer()
    build_index(enterprise, reader, screen)
    build_face_pages(enterprise, reader)
    print("Done. Output in %s" % DOCS_DIR)


if __name__ == "__main__":
    main()
