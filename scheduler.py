# scheduler.py
from copy import deepcopy

# List of available venues
venues = ["Auditorium", "Seminar Hall", "Classroom A101", "Computer lab", "Main Stage"]
working_hours = list(range(9, 18))  # 9 AM to 5 PM

def schedule_events_csp(events):
    # Sort events by priority (High → Medium → Low)
    priority_order = {"High": 1, "Medium": 2, "Low": 3}
    events = sorted(events, key=lambda e: priority_order[e.priority])

    # Initialize occupied slots: (venue, hour) -> event name, (resource, hour) -> event name
    venue_slots = {}
    resource_slots = {}

    def is_slot_free(event, start_hour, venue):
        # Check venue availability
        for h in range(start_hour, start_hour + event.duration):
            if (venue, h) in venue_slots:
                return False
            for res in event.resources:
                if (res.strip(), h) in resource_slots:
                    return False
        return True

    def assign_slot(event, start_hour, venue):
        # Assign venue & resources for the event
        for h in range(start_hour, start_hour + event.duration):
            venue_slots[(venue, h)] = event.name
            for res in event.resources:
                resource_slots[(res.strip(), h)] = event.name
        event.assigned_slot = f"{start_hour}:00–{start_hour + event.duration}:00"
        event.assigned_venue = venue

    def remove_slot(event, start_hour, venue):
        for h in range(start_hour, start_hour + event.duration):
            venue_slots.pop((venue, h), None)
            for res in event.resources:
                resource_slots.pop((res.strip(), h), None)
        event.assigned_slot = None
        event.assigned_venue = None

    # Backtracking scheduler
    def backtrack(index):
        if index == len(events):
            return True  # all events scheduled
        event = events[index]
        possible_venues = [event.venue] + [v for v in venues if v != event.venue]
        for hour in working_hours:
            if hour + event.duration > max(working_hours) + 1:
                continue
            for venue in possible_venues:
                if is_slot_free(event, hour, venue):
                    assign_slot(event, hour, venue)
                    if backtrack(index + 1):
                        return True
                    remove_slot(event, hour, venue)
        return False

    success = backtrack(0)
    if not success:
        print("⚠️ No valid schedule found! Consider increasing working hours or adding venues.")
    return success
