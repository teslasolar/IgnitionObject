# instance_factory.py - Build ISA-95 tag tree from config
# Jython 2.7 | Konomi Standard

from tags.enterprise import Enterprise
from tags.site import Site
from tags.area import Area
from tags.unit import Unit
from tags.equipment import Equipment


def build_tag_tree(config):
    """Build full ISA-95 hierarchy from nested dict.

    Config format:
    {
      "name": "Acme",
      "sites": [{
        "name": "PlantA", "provider": "default",
        "areas": [{
          "name": "North",
          "units": [{
            "name": "TankFarm1", "batch": False,
            "equipment": [
              {"name": "TK-101", "type": "vessel"},
              {"name": "TK-102", "type": "vessel"},
            ]
          }]
        }]
      }]
    }
    """
    ent = Enterprise(config["name"])

    for sc in config.get("sites", []):
        site = ent.add_site(Site(sc["name"], sc.get("provider", "default")))
        for ac in sc.get("areas", []):
            area = site.add_area(Area(ac["name"], ac.get("code", "")))
            for uc in ac.get("units", []):
                unit = area.add_unit(Unit(uc["name"], uc.get("batch", False)))
                for ec in uc.get("equipment", []):
                    eq = unit.add_equipment(
                        Equipment(ec["name"], ec.get("type", "generic"))
                    )
                    eq.init_heptahedron()

    return ent


# Default demo configuration
DEMO_CONFIG = {
    "name": "OilGas",
    "sites": [
        {
            "name": "Refinery1",
            "provider": "default",
            "areas": [
                {
                    "name": "North",
                    "units": [
                        {
                            "name": "TankFarm",
                            "batch": False,
                            "equipment": [
                                {"name": "TK-101", "type": "vessel"},
                                {"name": "TK-102", "type": "vessel"},
                                {"name": "PP-101", "type": "pump"},
                            ],
                        },
                    ],
                },
                {
                    "name": "South",
                    "units": [
                        {
                            "name": "Reactor",
                            "batch": True,
                            "equipment": [
                                {"name": "RX-201", "type": "vessel"},
                                {"name": "AG-201", "type": "motor"},
                                {"name": "VLV-201", "type": "valve"},
                            ],
                        },
                    ],
                },
            ],
        },
    ],
}
