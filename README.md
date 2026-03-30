# Perspective Heptahedron

7 faces. 1 solid. Rotate the data, not the screen.

Ignition 8.3 Perspective component architecture modeled as a 7-faced
geometric solid. Each face = one component palette. Each view = a rotation.
Each tag path = a data projection. Jython 2.7. Konomi Standard.
ISA-95/88/101/18.2 compliant.

## Multi-Compiler CLI

`hept.py` compiles the tag tree through generator pipelines into
JSON API, HTML views, and GitHub Pages output.

### Full compile

```bash
python hept.py all
```

Outputs everything: `docs/api/*.json`, `docs/views/*/`, `pages/views/*/`.

### Compile JSON API only

```bash
python hept.py api
```

Writes to `docs/api/`:

```
docs/api/tags.json          # equipment tag paths
docs/api/components.json    # flat component list
docs/api/templates.json     # UDT face templates
docs/api/view_types.json    # rotation definitions
docs/api/palette.json       # ISA-101 colors + alarms
docs/api/equipment/tk-101.json  # per-equipment data
```

### Compile views by rotation angle

```bash
python hept.py views equipment_faceplate
python hept.py views area_view
python hept.py views dashboard
```

### Compile full pages

```bash
python hept.py pages unit_detail
python hept.py pages mobile
```

### Query commands (stdout JSON)

```bash
# List all equipment tags
python hept.py tags

# List every component across all faces
python hept.py components

# Print UDT face templates
python hept.py templates

# Print full heptahedron definition
python hept.py faces

# Show visible faces for a rotation
python hept.py rotate equipment_faceplate
# => [{"face_id": 1, "name": "Display"},
#     {"face_id": 2, "name": "Input"},
#     {"face_id": 7, "name": "Symbol"}]
```

## Generator Pipeline

The CLI pipes params through generator functions. Each `gen_*`
function yields dicts that the next stage consumes:

```
gen_tags(config)        tag tree -> equipment dicts
    |
gen_api(config)         equipment -> JSON API payloads
    |
gen_views(config, vt)   equipment -> HTML view fragments
    |
gen_pages(config, vt)   fragments -> full HTML pages
    |
gen_components(config)  equipment -> flat component list
    |
gen_templates()         UDT definitions (no instances)
```

### Using generators in your own code

```python
from hept import gen_tags, gen_api, gen_components
from tags.instance_factory import DEMO_CONFIG

# Iterate equipment
for tag in gen_tags(DEMO_CONFIG):
    print(tag["tag_path"])  # [default]OilGas/Refinery1/...

# Build custom API
for api in gen_api(DEMO_CONFIG):
    post_to_gateway(api["endpoint"], api["payload"])

# Filter components by face
pumps = [c for c in gen_components(DEMO_CONFIG)
         if c["face"] == "symbol"]
```

### Custom config

```python
my_config = {
    "name": "MyPlant",
    "sites": [{
        "name": "East", "provider": "opcua",
        "areas": [{
            "name": "Packaging",
            "units": [{
                "name": "Line1", "batch": True,
                "equipment": [
                    {"name": "FLR-001", "type": "motor"},
                    {"name": "VLV-001", "type": "valve"},
                ]
            }]
        }]
    }]
}

from hept import compile_all
compile_all(my_config, "/path/to/output")
```

## GitHub Pages

The `docs/` directory is the GitHub Pages root. It serves:

- `index.html` - Equipment overview with heptahedron render
- `faces/*.html` - One page per palette face
- `api/*.json` - Static JSON API (fetch from JS)
- `views/*/` - Perspective-rendered views per rotation angle

### Fetching from the API

```javascript
// Get all tags
const tags = await fetch('/api/tags.json').then(r => r.json());

// Get equipment heptahedron
const hept = await fetch('/api/equipment/tk-101.json').then(r => r.json());

// Get components for a specific face
const comps = await fetch('/api/components.json').then(r => r.json());
const inputs = comps.filter(c => c.face === 'input');

// Get ISA-101 palette
const pal = await fetch('/api/palette.json').then(r => r.json());
document.body.style.setProperty('--alarm', pal.isa101.alarm);
```

### Rendering a Perspective view from API data

```javascript
async function renderFaceplate(equipName) {
    const eq = await fetch(`/api/equipment/${equipName}.json`)
        .then(r => r.json());
    const vt = await fetch('/api/view_types.json')
        .then(r => r.json());
    const visibleIds = vt.equipment_faceplate;

    const container = document.getElementById('view');
    for (const fid of visibleIds) {
        const face = eq.faces[fid];
        const card = document.createElement('div');
        card.className = 'face-card';
        card.innerHTML = `<h3>Face ${fid}: ${face.palette}</h3>`;
        for (const comp of face.components) {
            card.innerHTML += `<div class="component">
                <code>${comp.type}</code> ${comp.name}</div>`;
        }
        container.appendChild(card);
    }
}
renderFaceplate('tk-101');
```

## Structure

```
hept.py                    # Multi-compiler CLI
udt/                       # 7 face UDTs + heptahedron composite
  base_face.py             # Abstract face base class
  face_display.py          # Face 1: Display palette
  face_input.py            # Face 2: Input palette
  face_chart.py            # Face 3: Chart palette
  face_container.py        # Face 4: Container palette
  face_navigation.py       # Face 5: Navigation palette
  face_embedding.py        # Face 6: Embedding palette
  face_symbol.py           # Face 7: Symbol palette
  heptahedron.py           # 7-face composite + view types
  konomi.py                # ISA-101/18.2 helpers
tags/                      # ISA-95 hierarchy
  enterprise.py -> site.py -> area.py -> unit.py -> equipment.py
  instance_factory.py      # Build tag tree from config
renderer/                  # Tag tree -> HTML
  tag_reader.py            # Walk equipment nodes
  face_renderer.py         # Face -> HTML card
  screen_renderer.py       # 7 faces -> grid view
  html_writer.py           # Write docs/ output
  templates/               # HTML skeletons
docs/                      # GitHub Pages root
  index.html               # Equipment overview
  style.css                # ISA-101 dark theme
  faces/                   # Per-face pages
  api/                     # Static JSON API
  views/                   # Rendered Perspective views
pages/views/               # Full page renders per view type
build_prompts/             # Numbered build prompts (<250 tok)
tests/                     # Validation tests
```

## The 7 Faces

| # | Face | Palette | Role |
|---|------|---------|------|
| 1 | Display | `ia.display.*` | What you SEE |
| 2 | Input | `ia.input.*` | What you TOUCH |
| 3 | Chart | `ia.chart.*` | What you MEASURE |
| 4 | Container | `ia.container.*` | How it's ARRANGED |
| 5 | Navigation | `ia.navigation.*` | How you MOVE |
| 6 | Embedding | `ia.display.view` | Views INSIDE views |
| 7 | Symbol | `ia.symbol.*` | The THING itself |

## View Types (Rotations)

| View | Visible Faces |
|------|--------------|
| Site Overview | 1, 4, 5, 6 |
| Area View | 1, 3, 4, 5, 6, 7 |
| Unit Detail | 1, 2, 3, 6 |
| Equipment Faceplate | 1, 2, 7 |
| Alarm Summary | 1, 3, 4 |
| Dashboard | 1, 3, 4, 6 |
| Mobile | 1, 2, 4, 5 |
