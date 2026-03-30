#!/usr/bin/env python
# hept.py - Multi-compiler CLI for the Perspective Heptahedron
# Pass params through generator functions to compile:
#   tags -> JSON API -> HTML views -> GitHub Pages
# Jython 2.7 | Konomi Standard

import sys
import os
import json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from udt.heptahedron import Heptahedron, VIEW_TYPES
from udt.konomi import FACE_NAMES, ISA101_COLORS, ALARM_PRIORITIES
from tags.instance_factory import build_tag_tree, DEMO_CONFIG
from renderer.tag_reader import TagReader
from renderer.screen_renderer import ScreenRenderer
from renderer.face_renderer import FaceRenderer


# ── Generator Functions (yield pipeline stages) ──────────

def gen_tags(config):
    """Generate tag tree from config dict."""
    ent = build_tag_tree(config)
    reader = TagReader(ent)
    for path, eq in reader.walk_equipment():
        yield {"path": path, "tag_path": eq.get_tag_path(),
               "name": eq.name, "type": eq.equipment_type,
               "heptahedron": eq.heptahedron}


def gen_api(config):
    """Generate JSON API payloads from tag tree."""
    for tag in gen_tags(config):
        h = tag["heptahedron"]
        yield {
            "endpoint": "equipment/%s" % tag["name"].lower(),
            "payload": {
                "tag_path": tag["tag_path"],
                "name": tag["name"],
                "type": tag["type"],
                "faces": {fid: f.to_dict() for fid, f in h.faces.items()},
            },
        }


def gen_views(config, view_type="equipment_faceplate"):
    """Generate HTML view fragments per equipment."""
    sr = ScreenRenderer()
    for tag in gen_tags(config):
        h = tag["heptahedron"]
        yield {
            "name": tag["name"],
            "tag_path": tag["tag_path"],
            "view_type": view_type,
            "html": sr.render_rotation(h, view_type),
        }


def gen_pages(config, view_type="equipment_faceplate"):
    """Generate full HTML pages per equipment."""
    base = _read_base_template()
    for view in gen_views(config, view_type):
        nav = _page_nav(config, view_type)
        html = base.replace("{{TITLE}}", "%s - %s" % (
            view["name"], view["view_type"].replace("_", " ").title()))
        html = html.replace("{{NAV}}", nav)
        html = html.replace("{{CONTENT}}", view["html"])
        yield {"name": view["name"], "html": html}


def gen_components(config):
    """Generate flat component list across all equipment."""
    for tag in gen_tags(config):
        h = tag["heptahedron"]
        for face in h.all_faces():
            for comp in face.components:
                yield {
                    "equipment": tag["name"],
                    "face": face.PALETTE_NAME,
                    "face_id": face.FACE_ID,
                    "component": comp["type"],
                    "name": comp["name"],
                    "tag_path": tag["tag_path"],
                }


def gen_templates():
    """Generate UDT template definitions (no instances)."""
    h = Heptahedron("")
    for face in h.all_faces():
        yield {
            "face_id": face.FACE_ID,
            "palette": face.PALETTE_NAME,
            "description": face.DESCRIPTION,
            "components": [
                {"type": c["type"], "name": c["name"], "desc": c["desc"]}
                for c in face.components
            ],
        }


# ── Compile Targets ──────────────────────────────────────

def compile_api(config, out_dir):
    """Write JSON API files to out_dir."""
    # Components list
    comps = list(gen_components(config))
    _write_json(os.path.join(out_dir, "components.json"), comps)
    # Templates
    tpls = list(gen_templates())
    _write_json(os.path.join(out_dir, "templates.json"), tpls)
    # Tag list
    tags = [{"tag_path": t["tag_path"], "name": t["name"],
             "type": t["type"]} for t in gen_tags(config)]
    _write_json(os.path.join(out_dir, "tags.json"), tags)
    # Per-equipment
    for api in gen_api(config):
        _write_json(os.path.join(out_dir, api["endpoint"] + ".json"),
                     api["payload"])
    # View types
    _write_json(os.path.join(out_dir, "view_types.json"), VIEW_TYPES)
    # Konomi palette
    _write_json(os.path.join(out_dir, "palette.json"), {
        "isa101": ISA101_COLORS,
        "alarms": {str(k): v for k, v in ALARM_PRIORITIES.items()},
        "faces": {str(k): v for k, v in FACE_NAMES.items()},
    })


def compile_views(config, view_type, out_dir):
    """Write HTML view files to out_dir."""
    for view in gen_views(config, view_type):
        fname = view["name"].lower().replace("-", "_") + ".html"
        _write_file(os.path.join(out_dir, fname), view["html"])


def compile_pages(config, view_type, out_dir):
    """Write full HTML pages to out_dir."""
    for page in gen_pages(config, view_type):
        fname = page["name"].lower().replace("-", "_") + ".html"
        _write_file(os.path.join(out_dir, fname), page["html"])
    _write_view_index(config, view_type, out_dir)


def compile_all(config, base_dir):
    """Full compile: API + views + pages."""
    api_dir = os.path.join(base_dir, "docs", "api")
    views_dir = os.path.join(base_dir, "docs", "views")
    for vt in VIEW_TYPES:
        vt_dir = os.path.join(views_dir, vt)
        compile_views(config, vt, vt_dir)
        compile_pages(config, vt, os.path.join(base_dir, "pages", "views", vt))
    compile_api(config, api_dir)
    # Rebuild main docs
    from renderer.html_writer import main as build_docs
    build_docs()
    # Generate ISA-95 leveled index.html for every directory
    from renderer.index_gen import walk_and_generate
    walk_and_generate(base_dir)


# ── Helpers ──────────────────────────────────────────────

def _write_json(path, data):
    d = os.path.dirname(path)
    if d and not os.path.exists(d):
        os.makedirs(d)
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
    print("JSON: %s" % path)


def _write_file(path, content):
    d = os.path.dirname(path)
    if d and not os.path.exists(d):
        os.makedirs(d)
    with open(path, "w") as f:
        f.write(content)
    print("HTML: %s" % path)


def _read_base_template():
    tpl = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "renderer", "templates", "base.html")
    with open(tpl, "r") as f:
        return f.read()


def _page_nav(config, current_vt):
    links = ['<a href="../../docs/index.html">Overview</a>']
    for vt in sorted(VIEW_TYPES.keys()):
        label = vt.replace("_", " ").title()
        cls = ' class="active"' if vt == current_vt else ""
        links.append('<a href="../%s/index.html"%s>%s</a>' % (vt, cls, label))
    return '<nav class="hept-nav">\n%s\n</nav>' % "\n".join(links)


def _write_view_index(config, view_type, out_dir):
    base = _read_base_template()
    links = []
    for tag in gen_tags(config):
        fname = tag["name"].lower().replace("-", "_") + ".html"
        links.append('<a href="%s" class="view-link">%s <code>%s</code></a>' % (
            fname, tag["name"], tag["tag_path"]))
    content = ('<h2>%s</h2>\n<div class="view-index">\n%s\n</div>'
               % (view_type.replace("_", " ").title(), "\n".join(links)))
    html = base.replace("{{TITLE}}", view_type.replace("_", " ").title())
    html = html.replace("{{NAV}}", _page_nav(config, view_type))
    html = html.replace("{{CONTENT}}", content)
    _write_file(os.path.join(out_dir, "index.html"), html)


# ── CLI ──────────────────────────────────────────────────

USAGE = """hept.py - Perspective Heptahedron Multi-Compiler

Usage:
  python hept.py <command> [options]

Commands:
  all                      Full compile (API + views + pages + indexes)
  api                      Compile JSON API to docs/api/
  views  [view_type]       Compile HTML views to docs/views/
  pages  [view_type]       Compile full pages to pages/views/
  indexes                  Generate ISA-95 leveled index.html everywhere
  tags                     Print tag list as JSON
  components               Print component list as JSON
  templates                Print UDT templates as JSON
  faces                    Print face definitions as JSON
  rotate <view_type>       Print visible faces for view type
  boot                     Run ASS-OS kernel consciousness boot
  kernel                   Print kernel state as JSON
  prasm  <file.asm>        Assemble PRASM file to binary
  spine                    Print prime recursion spine
  phi    [n_steps]         Print phi orbit convergence

View types:
  site_overview, area_view, unit_detail, equipment_faceplate,
  alarm_summary, dashboard, mobile
"""


def main():
    args = sys.argv[1:]
    if not args:
        print(USAGE)
        return

    cmd = args[0]
    base = os.path.dirname(os.path.abspath(__file__))
    config = DEMO_CONFIG

    if cmd == "all":
        compile_all(config, base)

    elif cmd == "api":
        compile_api(config, os.path.join(base, "docs", "api"))

    elif cmd == "views":
        vt = args[1] if len(args) > 1 else "equipment_faceplate"
        compile_views(config, vt, os.path.join(base, "docs", "views", vt))

    elif cmd == "pages":
        vt = args[1] if len(args) > 1 else "equipment_faceplate"
        compile_pages(config, vt, os.path.join(base, "pages", "views", vt))

    elif cmd == "indexes":
        from renderer.index_gen import walk_and_generate
        walk_and_generate(base)

    elif cmd == "tags":
        tags = [{"tag_path": t["tag_path"], "name": t["name"],
                 "type": t["type"]} for t in gen_tags(config)]
        print(json.dumps(tags, indent=2))

    elif cmd == "components":
        print(json.dumps(list(gen_components(config)), indent=2))

    elif cmd == "templates":
        print(json.dumps(list(gen_templates()), indent=2))

    elif cmd == "faces":
        h = Heptahedron("")
        print(json.dumps(h.to_dict(), indent=2))

    elif cmd == "rotate":
        vt = args[1] if len(args) > 1 else "equipment_faceplate"
        ids = VIEW_TYPES.get(vt, [])
        result = [{"face_id": i, "name": FACE_NAMES.get(i)} for i in ids]
        print(json.dumps(result, indent=2))

    elif cmd == "boot":
        from kernel.boot import Kernel
        k = Kernel()
        k.boot()
        for line in k.log:
            print(line)
        print(json.dumps(k.to_dict(), indent=2))

    elif cmd == "kernel":
        from kernel.boot import Kernel
        k = Kernel()
        k.boot()
        print(json.dumps(k.to_dict(), indent=2))

    elif cmd == "prasm":
        from kernel.assembler import assemble_file
        from kernel.opcodes import decode as decode_op
        path = args[1] if len(args) > 1 else os.path.join(
            base, "kernel", "programs", "boot.asm")
        words = assemble_file(path)
        for i, w in enumerate(words):
            d = decode_op(w)
            print("%03d: 0x%016X  op=%d dst=%d src1=%d src2=%d imm=%d" % (
                i, w, d["opcode"], d["dst"], d["src1"], d["src2"], d["imm"]))
        print("Total: %d instructions" % len(words))

    elif cmd == "spine":
        from kernel.primes import SPINE, SPINE_2, SPINE_3
        from kernel.geometry import RING_MODES
        for k in range(8):
            m = RING_MODES[k]
            print("R%d: p^%d(1)=%d  freq=%.1fHz  mode=%s  sym=%s" % (
                k, k, m["prime"], m["freq_hz"], m["name"], m["symmetry"]))

    elif cmd == "phi":
        from kernel.phi import phi_orbit, phi_sequence, PHI_INV
        n = int(args[1]) if len(args) > 1 else 50
        seq = phi_sequence(n)
        for i, v in enumerate(seq):
            delta = abs(v - PHI_INV)
            bar = "#" * int(max(0, 40 - delta * 200))
            print("%3d: %.15f  d=%.10f %s" % (i, v, delta, bar))
        print("target: %.15f (never arrives)" % PHI_INV)

    else:
        print("Unknown command: %s" % cmd)
        print(USAGE)


if __name__ == "__main__":
    main()
