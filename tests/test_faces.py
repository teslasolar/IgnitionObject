#!/usr/bin/env python
# test_faces.py - Verify all 7 faces instantiate correctly
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from udt.face_display import DisplayFace
from udt.face_input import InputFace
from udt.face_chart import ChartFace
from udt.face_container import ContainerFace
from udt.face_navigation import NavigationFace
from udt.face_embedding import EmbeddingFace
from udt.face_symbol import SymbolFace
from udt.heptahedron import Heptahedron

FACE_CLASSES = [
    DisplayFace, InputFace, ChartFace, ContainerFace,
    NavigationFace, EmbeddingFace, SymbolFace,
]

def test_all_faces():
    for cls in FACE_CLASSES:
        face = cls("[default]Test/Path")
        assert face.FACE_ID >= 1 and face.FACE_ID <= 7, \
            "%s has invalid face_id" % cls.__name__
        assert face.PALETTE_NAME, "%s missing palette_name" % cls.__name__
        assert len(face.components) == 5, \
            "%s has %d components, expected 5" % (cls.__name__, len(face.components))
        errors = face.validate()
        assert not errors, "%s validation failed: %s" % (cls.__name__, errors)
    print("PASS: all 7 faces valid")

def test_heptahedron():
    h = Heptahedron("[default]OilGas/North/TK-101")
    assert len(h.faces) == 7, "Expected 7 faces, got %d" % len(h.faces)
    errors = h.validate()
    assert not errors, "Heptahedron validation: %s" % errors
    # Test rotation
    visible = h.rotate("equipment_faceplate")
    assert len(visible) == 3, "Faceplate should show 3 faces"
    visible_ids = [f.FACE_ID for f in visible]
    assert 1 in visible_ids and 2 in visible_ids and 7 in visible_ids
    print("PASS: heptahedron valid, rotation works")

def test_tag_binding():
    h = Heptahedron("[default]Test")
    h.bind_tag("[default]OilGas/South/TK-201")
    assert h.tag_path == "[default]OilGas/South/TK-201"
    for face in h.all_faces():
        assert face.tag_path == "[default]OilGas/South/TK-201"
    print("PASS: tag rebinding works")

if __name__ == "__main__":
    test_all_faces()
    test_heptahedron()
    test_tag_binding()
    print("ALL TESTS PASSED")
