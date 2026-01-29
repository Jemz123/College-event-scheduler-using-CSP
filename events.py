# events.py
class Event:
    def __init__(self, name, duration, venue, resources=None, priority="Medium"):
        self.name = name
        self.duration = duration
        self.venue = venue
        self.resources = resources if resources else []
        self.priority = priority
        self.assigned_slot = None       # Added
        self.assigned_venue = None      # Added

    def to_dict(self):
        return {
            "name": self.name,
            "duration": self.duration,
            "venue": self.venue,
            "resources": self.resources,
            "priority": self.priority,
            "assigned_slot": self.assigned_slot,       # Added
            "assigned_venue": self.assigned_venue      # Added
        }

    @classmethod
    def from_dict(cls, data):
        e = cls(
            name=data.get("name", ""),
            duration=data.get("duration", 0),
            venue=data.get("venue", ""),
            resources=data.get("resources", []),
            priority=data.get("priority", "Medium")
        )
        e.assigned_slot = data.get("assigned_slot")     # Added
        e.assigned_venue = data.get("assigned_venue")   # Added
        return e
