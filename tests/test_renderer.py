#!/usr/bin/env python
# test_renderer.py - Verify HTML rendering
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from udt.heptahedron import Heptahedron
from renderer.face_renderer import FaceRenderer
from renderer.screen_renderer import ScreenRenderer

def test_face_render():
    h = Heptahedron("[default]Test/TK-101")
    fr = FaceRenderer()
    for face in h.all_faces():
        html = fr.render(face)
        assert "face-card" in html, "Missing face-card class"
        assert face.PALETTE_NAME.upper() in html
        assert "component" in html
    print("PASS: all faces render to HTML")

def test_screen_render():
    h = Heptahedron("[default]Test/TK-101")
    sr = ScreenRenderer()
    html = sr.render_full(h)
    assert "face-grid" in html
    assert "perspective-view" in html
    for fid in range(1, 8):
        assert ("Face %d" % fid) in html
    print("PASS: full screen renders all 7 faces")

def test_rotation_render():
    h = Heptahedron("[default]Test/TK-101")
    sr = ScreenRenderer()
    html = sr.render_rotation(h, "equipment_faceplate")
    assert "DISPLAY" in html
    assert "INPUT" in html
    assert "SYMBOL" in html
    assert "CHART" not in html
    print("PASS: rotation renders correct subset")

if __name__ == "__main__":
    test_face_render()
    test_screen_render()
    test_rotation_render()
    print("ALL TESTS PASSED")
