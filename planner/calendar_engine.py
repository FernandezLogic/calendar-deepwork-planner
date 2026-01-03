import subprocess
from datetime import datetime

def hhmm_offset(hhmm: str) -> str:
    h, m = map(int, hhmm.split(":"))
    return f"base + {h}*hours + {m}*minutes"

def date_components(date_str: str):
    dt = datetime.strptime(date_str, "%Y-%m-%d")
    return dt.year, dt.month, dt.day

def create_events(calendar_name: str, tasks: list, date: str):
    year, month, day = date_components(date)

    event_cmds = []
    for t in tasks:
        event_cmds.append(
            f'make new event with properties {{summary:"{t["name"]}", '
            f'start date:{hhmm_offset(t["start"])}, '
            f'end date:{hhmm_offset(t["end"])}}}'
        )

    events_block = "\n        ".join(event_cmds)

    applescript = f'''
tell application "Calendar"
    set targetCal to null

    repeat with c in calendars
        if name of c is "{calendar_name}" then
            set targetCal to c
            exit repeat
        end if
    end repeat

    if targetCal is null then
        error "Calendar '{calendar_name}' does not exist."
    end if

    set d to (current date)
    set year of d to {year}
    set month of d to {month}
    set day of d to {day}
    set base to d - (time of d)

    tell targetCal
        {events_block}
    end tell
end tell
'''
    subprocess.run(["osascript", "-e", applescript], check=True)
