# 04 TAGS
Implement ISA-95 hierarchy: enterprise.py, site.py, area.py,
unit.py, equipment.py. Each has name, parent, children, walk().
Equipment is leaf node, holds one Heptahedron instance.
get_tag_path() returns [provider]Enterprise/Site/Area/Unit/Equip.
instance_factory.py: build_tag_tree(config_dict) creates full tree.
Include DEMO_CONFIG with OilGas/Refinery1/North+South demo data.
