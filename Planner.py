from planner.schedule_loader import load_schedule
from planner.calendar_engine import create_events

schedule = load_schedule("schedules/today.yaml")
create_events(schedule["calendar"], schedule["tasks"],schedule["date"])
