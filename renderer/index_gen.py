#!/usr/bin/env python
# index_gen.py - Generate ISA-95 leveled index.html per directory
# Root=L4:Enterprise, depth1=L3:MOM, depth2=L2:Control,
# depth3=L1:Sensing, depth4=L0:Process
# Jython 2.7 | Konomi Standard

import os
import json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ISA-95 levels mapped to directory depth
ISA_LEVELS = {
    0: {"id": "L4", "name": "Enterprise", "scope": "Business Planning",
        "time": "days-months", "color": "#CC0000"},
    1: {"id": "L3", "name": "MOM",        "scope": "Execution",
        "time": "shifts-days", "color": "#FF6600"},
    2: {"id": "L2", "name": "Control",    "scope": "Supervision",
        "time": "sec-hours",  "color": "#FFCC00"},
    3: {"id": "L1", "name": "Sensing",    "scope": "Direct Control",
        "time": "ms-sec",     "color": "#00CCCC"},
    4: {"id": "L0", "name": "Process",    "scope": "Physical",
        "time": "continuous",  "color": "#00AA00"},
}

# Directories to skip
SKIP = {".git", "__pycache__", "node_modules", "templates"}

# Directory descriptions
DIR_DESC = {
    "":                "Perspective Heptahedron project root",
    "udt":             "UDT face definitions (7 palettes)",
    "tags":            "ISA-95 tag hierarchy instances",
    "renderer":        "Tag-to-HTML rendering pipeline",
    "docs":            "GitHub Pages output root",
    "docs/api":        "Static JSON API endpoints",
    "docs/api/equipment": "Per-equipment heptahedron JSON",
    "docs/faces":      "Per-face detail pages",
    "docs/views":      "Perspective-rendered view rotations",
    "pages":           "Full page renders with nav",
    "pages/views":     "View type index + per-equipment pages",
    "tests":           "Validation test suite",
    "kernel":          "ASS-OS Irrational Kernel (PRASM)",
    "kernel/programs": "PRASM assembly programs",
    "build_prompts":   "Numbered build prompts (<250 tok each)",
}


def get_level(depth):
    """Return ISA level dict for a given directory depth."""
    clamped = min(depth, max(ISA_LEVELS.keys()))
    return ISA_LEVELS[clamped]


def css_path(depth):
    """Relative path to docs/style.css from depth."""
    if depth == 0:
        return "docs/style.css"
    # From a dir at depth N, go up N levels then into docs/
    ups = "../" * depth
    return ups + "docs/style.css"


def list_children(dir_path):
    """List child dirs and files (no hidden, no pycache)."""
    dirs = []
    files = []
    try:
        entries = sorted(os.listdir(dir_path))
    except OSError:
        return dirs, files
    for e in entries:
        if e.startswith(".") or e in SKIP:
            continue
        full = os.path.join(dir_path, e)
        if os.path.isdir(full):
            dirs.append(e)
        elif os.path.isfile(full) and e != "index.html":
            files.append(e)
    return dirs, files


def rel_key(dir_path):
    """Get relative path from ROOT for description lookup."""
    rel = os.path.relpath(dir_path, ROOT)
    if rel == ".":
        return ""
    return rel.replace(os.sep, "/")


def build_breadcrumb(rel, depth):
    """Build ISA-95 breadcrumb trail."""
    if depth == 0:
        return ""
    parts = rel.split("/") if rel else []
    crumbs = ['<a href="%sindex.html">L4: Root</a>' % ("../" * depth)]
    for i, part in enumerate(parts):
        d = i + 1
        lvl = get_level(d)
        ups = "../" * (depth - d)
        href = "%sindex.html" % ups if d < depth else "#"
        crumbs.append('<a href="%s">%s: %s</a>' % (href, lvl["id"], part))
    return '<nav class="breadcrumb">%s</nav>' % " / ".join(crumbs)


def build_index_html(dir_path, depth):
    """Generate index.html content for a directory."""
    rel = rel_key(dir_path)
    lvl = get_level(depth)
    name = os.path.basename(dir_path) or "IgnitionObject"
    desc = DIR_DESC.get(rel, name)
    dirs, files = list_children(dir_path)

    # Child directory cards
    dir_cards = []
    for d in dirs:
        child_depth = depth + 1
        child_lvl = get_level(child_depth)
        child_rel = (rel + "/" + d) if rel else d
        child_desc = DIR_DESC.get(child_rel, d)
        dir_cards.append(
            '<a href="%s/index.html" class="dir-card" '
            'style="border-left-color:%s">'
            '<span class="dir-level">%s</span>'
            '<span class="dir-name">%s/</span>'
            '<span class="dir-desc">%s</span>'
            '</a>' % (d, child_lvl["color"], child_lvl["id"],
                       d, child_desc)
        )

    # File list
    file_items = []
    for f in files:
        ext = os.path.splitext(f)[1]
        fclass = "file-py" if ext == ".py" else (
            "file-json" if ext == ".json" else (
            "file-html" if ext in (".html", ".css") else (
            "file-md" if ext == ".md" else "file-other")))
        file_items.append(
            '<a href="%s" class="file-item %s">'
            '<code>%s</code></a>' % (f, fclass, f)
        )

    breadcrumb = build_breadcrumb(rel, depth)
    css = css_path(depth)

    return INDEX_TPL % {
        "title": "%s: %s" % (lvl["id"], name),
        "css_path": css,
        "level_id": lvl["id"],
        "level_name": lvl["name"],
        "level_scope": lvl["scope"],
        "level_time": lvl["time"],
        "level_color": lvl["color"],
        "dir_name": name,
        "description": desc,
        "breadcrumb": breadcrumb,
        "depth": depth,
        "dir_cards": "\n".join(dir_cards) if dir_cards else '<p class="empty">No subdirectories</p>',
        "file_items": "\n".join(file_items) if file_items else '<p class="empty">No files</p>',
        "child_count": len(dirs),
        "file_count": len(files),
    }


INDEX_TPL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(title)s - Perspective Heptahedron</title>
<link rel="stylesheet" href="%(css_path)s">
<style>
.level-badge{display:inline-block;padding:0.25rem 0.75rem;border-radius:4px;
  font-weight:700;font-size:1.1rem;color:#fff;background:%(level_color)s}
.level-meta{color:var(--text-dim);font-size:0.85rem;margin-top:0.25rem}
.breadcrumb{padding:0.5rem 2rem;background:var(--surface);font-size:0.85rem;
  border-bottom:1px solid var(--card)}
.breadcrumb a{color:var(--transition);text-decoration:none}
.breadcrumb a:hover{text-decoration:underline}
.dir-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));
  gap:0.75rem;margin:1rem 0}
.dir-card{display:block;background:var(--surface);padding:0.75rem 1rem;
  border-radius:8px;border-left:4px solid var(--normal);color:var(--text);
  text-decoration:none}
.dir-card:hover{background:var(--card)}
.dir-level{font-weight:700;font-size:0.8rem;margin-right:0.5rem;opacity:0.7}
.dir-name{font-weight:600;display:block}
.dir-desc{color:var(--text-dim);font-size:0.8rem;display:block;margin-top:0.15rem}
.file-grid{display:flex;flex-wrap:wrap;gap:0.5rem;margin:1rem 0}
.file-item{display:inline-block;padding:0.35rem 0.75rem;border-radius:4px;
  background:var(--surface);color:var(--text);text-decoration:none;font-size:0.85rem}
.file-item:hover{background:var(--card)}
.file-py code{color:#00AA00}.file-json code{color:#FFCC00}
.file-html code{color:#00CCCC}.file-md code{color:#FF6600}
.file-other code{color:var(--text-dim)}
.counts{color:var(--text-dim);font-size:0.85rem;margin:0.5rem 0}
.empty{color:var(--text-dim);font-style:italic;font-size:0.85rem}
section{margin-bottom:2rem}
section h2{font-size:1rem;margin-bottom:0.5rem;border-bottom:1px solid var(--card);
  padding-bottom:0.25rem}
</style>
</head>
<body>
<header>
<h1><span class="level-badge">%(level_id)s</span> %(dir_name)s</h1>
<p class="level-meta">%(level_name)s &middot; %(level_scope)s &middot; %(level_time)s</p>
<p>%(description)s</p>
</header>
%(breadcrumb)s
<main>
<p class="counts">%(child_count)d directories &middot; %(file_count)d files &middot; depth %(depth)d</p>
<section>
<h2>Directories</h2>
<div class="dir-grid">
%(dir_cards)s
</div>
</section>
<section>
<h2>Files</h2>
<div class="file-grid">
%(file_items)s
</div>
</section>
</main>
<footer><p>Konomi Standard &middot; ISA-95 Hierarchy &middot; Perspective Heptahedron</p></footer>
</body>
</html>"""


def walk_and_generate(root_dir):
    """Walk all directories and generate index.html files."""
    generated = []
    for dirpath, dirnames, filenames in os.walk(root_dir):
        # Filter out skipped dirs
        dirnames[:] = [d for d in dirnames
                       if d not in SKIP and not d.startswith(".")]
        dirnames.sort()

        rel = os.path.relpath(dirpath, root_dir)
        depth = 0 if rel == "." else rel.count(os.sep) + 1

        html = build_index_html(dirpath, depth)
        out = os.path.join(dirpath, "index.html")
        with open(out, "w") as f:
            f.write(html)
        generated.append(out)
        print("Index: %s [%s depth=%d]" % (
            out, get_level(depth)["id"], depth))

    return generated


if __name__ == "__main__":
    walk_and_generate(ROOT)
    print("Done.")
