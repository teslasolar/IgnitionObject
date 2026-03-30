# unit.py - ISA-88 Unit / ProcessCell level
# Jython 2.7 | Konomi Standard

class Unit:
    """ISA-88 procedural boundary. Contains Equipment."""

    def __init__(self, name, batch_capable=False):
        self.name = name
        self.batch_capable = batch_capable
        self.parent = None
        self.equipment = []

    def add_equipment(self, equip):
        equip.parent = self
        self.equipment.append(equip)
        return equip

    def get_path(self):
        prefix = self.parent.get_path() + "/" if self.parent else ""
        return prefix + self.name

    def walk(self):
        yield (self.get_path(), self)
        for eq in self.equipment:
            for item in eq.walk():
                yield item

    def to_dict(self):
        return {
            "type": "Unit",
            "name": self.name,
            "batch_capable": self.batch_capable,
            "equipment": [e.to_dict() for e in self.equipment],
        }

    def __repr__(self):
        return "Unit(%s, %d equipment)" % (self.name, len(self.equipment))
