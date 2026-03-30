# enterprise.py - ISA-95 Enterprise root
# Jython 2.7 | Konomi Standard

class Enterprise:
    """Top of ISA-95 hierarchy. Contains Sites."""

    def __init__(self, name, enterprise_id=""):
        self.name = name
        self.enterprise_id = enterprise_id or name
        self.sites = []

    def add_site(self, site):
        site.parent = self
        self.sites.append(site)
        return site

    def get_path(self):
        return self.name

    def walk(self):
        """Yield (path, node) for entire tree."""
        yield (self.get_path(), self)
        for site in self.sites:
            for item in site.walk():
                yield item

    def to_dict(self):
        return {
            "type": "Enterprise",
            "name": self.name,
            "id": self.enterprise_id,
            "sites": [s.to_dict() for s in self.sites],
        }

    def __repr__(self):
        return "Enterprise(%s, %d sites)" % (self.name, len(self.sites))
