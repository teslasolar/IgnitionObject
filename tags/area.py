# area.py - ISA-95 Area level (Level 3)
# Jython 2.7 | Konomi Standard

class Area:
    """ISA-95 Level 3 production area. Contains Units."""

    def __init__(self, name, area_code=""):
        self.name = name
        self.area_code = area_code or name
        self.parent = None
        self.units = []

    def add_unit(self, unit):
        unit.parent = self
        self.units.append(unit)
        return unit

    def get_path(self):
        prefix = self.parent.get_path() + "/" if self.parent else ""
        return prefix + self.name

    def walk(self):
        yield (self.get_path(), self)
        for unit in self.units:
            for item in unit.walk():
                yield item

    def to_dict(self):
        return {
            "type": "Area",
            "name": self.name,
            "code": self.area_code,
            "units": [u.to_dict() for u in self.units],
        }

    def __repr__(self):
        return "Area(%s, %d units)" % (self.name, len(self.units))
