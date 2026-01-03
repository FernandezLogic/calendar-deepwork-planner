

# calendar-deepwork-planner

A deterministic deep-work and life-structure planner for macOS, built on top of Apple Calendar and iCloud.

This tool lets you define daily schedules declaratively in YAML (with explicit dates), then materializes them as Apple Calendar events via AppleScript and Python. The result syncs automatically to iPhone and other Apple devices through iCloud.

No UI. No SaaS. No magic. Just control over time.

---

## Why this exists

Most productivity tools optimize tracking instead of execution.

This project is built around a different philosophy:
- Deep work requires large, uninterrupted blocks
- Creativity and emotional regulation require intentional boredom
- Time should be planned deterministically, not reactively

The calendar becomes the source of truth.

---

## Features

- YAML-defined daily schedules
- Explicit date targeting (future-safe, reproducible)
- Apple Calendar + iCloud sync
- Deep work blocks
- Intentional boredom / low-stimulation blocks
- Zero UI, zero background services
- Scriptable, deterministic workflow

---

## Project structure

    .
    ├── Planner.py              Entry point
    ├── planner/
    │   ├── calendar_engine.py  AppleScript calendar integration
    │   └── schedule_loader.py  YAML loader
    ├── schedules/
    │   └── tomorrow.yaml       Example daily plan
    ├── venv/                   Python virtual environment (ignored)
    └── README.md

---

## Requirements

- macOS
- Apple Calendar
- An existing iCloud calendar (created manually)
- Python 3.11+

The script intentionally does not create calendars.
You create the iCloud calendar once; the tool only manages events.

---

## Schedule format (YAML)

Example schedule file:

    calendar: Работа
    date: "2026-01-04"

    tasks:
      - name: Deep Work Block 1
        start: "09:00"
        end: "11:00"

      - name: Boredom (No Input)
        start: "13:00"
        end: "14:00"

Rules:
- date is explicit and required
- start / end are offsets within that day
- Times are local

---

## Usage

Activate the virtual environment:

    source venv/bin/activate

Run the planner:

    python3 Planner.py

Events will be created on the specified date inside the specified calendar and synced via iCloud.

---

## Design principles

- Determinism over convenience
- Explicit dates over implicit “today”
- Boredom as a first-class concept
- Calendars as execution tools, not archives
- No abstractions you can’t reason about

---

## Roadmap

- CLI flags (schedule selection, date overrides)
- Idempotent runs (clear day before insert)
- Validation (overlaps, gaps)
- Auto-generation of deep-work blocks
- Multi-day scheduling

---

## License

MIT