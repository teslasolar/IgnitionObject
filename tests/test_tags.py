#!/usr/bin/env python
# test_tags.py - Verify ISA-95 tag tree builds correctly
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tags.instance_factory import build_tag_tree, DEMO_CONFIG

def test_tree_build():
    ent = build_tag_tree(DEMO_CONFIG)
    assert ent.name == "OilGas"
    assert len(ent.sites) == 1
    site = ent.sites[0]
    assert site.name == "Refinery1"
    assert len(site.areas) == 2
    print("PASS: tree structure correct")

def test_equipment_paths():
    ent = build_tag_tree(DEMO_CONFIG)
    paths = []
    for path, node in ent.walk():
        if hasattr(node, "heptahedron") and node.heptahedron:
            paths.append(node.get_tag_path())
    assert len(paths) == 6, "Expected 6 equipment, got %d" % len(paths)
    assert "[default]OilGas/Refinery1/North/TankFarm/TK-101" in paths
    print("PASS: equipment paths correct")

def test_heptahedron_at_leaves():
    ent = build_tag_tree(DEMO_CONFIG)
    for path, node in ent.walk():
        if hasattr(node, "heptahedron"):
            assert node.heptahedron is not None, \
                "%s missing heptahedron" % path
            assert len(node.heptahedron.faces) == 7
    print("PASS: all equipment has 7-face heptahedron")

if __name__ == "__main__":
    test_tree_build()
    test_equipment_paths()
    test_heptahedron_at_leaves()
    print("ALL TESTS PASSED")
