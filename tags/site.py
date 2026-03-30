# site.py - ISA-95 Site level
# Jython 2.7 | Konomi Standard

class Site:
    """ISA-95 Level 4/3 boundary. Contains Areas."""

    def __init__(self, name, provider="default"):
        self.name = name
        self.provider = provider
        self.parent = None
        self.areas = []

    def add_area(self, area):
        area.parent = self
        self.areas.append(area)
        return area

    def get_path(self):
        prefix = self.parent.get_path() + "/" if self.parent else ""
        return prefix + self.name

    def walk(self):
        yield (self.get_path(), self)
        for area in self.areas:
            for item in area.walk():
                yield item

    def to_dict(self):
        return {
            "type": "Site",
            "name": self.name,
            "provider": self.provider,
            "areas": [a.to_dict() for a in self.areas],
        }

    def __repr__(self):
        return "Site(%s, %d areas)" % (self.name, len(self.areas))
