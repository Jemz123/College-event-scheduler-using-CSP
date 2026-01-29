from events import Event

events_list = []

n = int(input("Enter number of events: "))
for i in range(n):
    name = input("Enter Event Name: ")
    date = input("Enter Date (DD-MM-YYYY): ")
    start_time = input("Enter Preferred Start Time (HH:MM): ")
    duration = int(input("Enter Duration (hours): "))
    venue_pref = input("Enter Venue Preference: ")
    resources = input("Enter Resources (comma separated): ").split(',')
    priority = input("Enter Priority (High/Medium/Low): ")
    
    event = Event(name, date, start_time, duration, venue_pref, resources, priority)
    events_list.append(event)
from scheduler import schedule_event

for event in events_list:
    if schedule_event(event):
        print(f"{event.name} scheduled at {event.assigned_slot} in {event.assigned_venue}")
    else:
        print(f"Could not schedule {event.name}, please resolve manually")
print("\nFinal Event Schedule")
print("Time\tVenue\t\tEvent")
for event in events_list:
    if event.assigned_slot:
        print(f"{event.assigned_slot}\t{event.assigned_venue}\t{event.name}")