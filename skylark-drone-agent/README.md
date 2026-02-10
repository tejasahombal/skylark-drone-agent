Drone Operations Coordinator AI

A conversational AI agent that assists with coordinating drone operations by managing pilots, drones, missions, and operational conflicts in real time.

---

Hosted Prototype

Live Application (Streamlit Cloud):  
https://skylark-drone-agent-b9nn89yyxajq38kbn3poij.streamlit.app/

The application is fully hosted and testable without any local setup.

---

Problem Statement

Drone operations coordination involves high-context, real-time decision-making across:

- Pilot availability, skills, and certifications
- Drone availability, capabilities, and maintenance
- Mission timelines and priorities
- Conflict detection and resolution
- Urgent operational reassignments

Currently, this process is often manual and spread across spreadsheets and messages, leading to errors and inefficiencies.

---

Solution Overview

The Drone Operations Coordinator AI acts as a conversational assistant that:

- Reads live operational data from Google Sheets
- Matches pilots and drones to missions based on requirements
- Detects scheduling, skill, and equipment conflicts
- Supports urgent reassignment scenarios
- Syncs updates back to Google Sheets

All recommendations are rule-based and explainable, ensuring transparency and human-in-the-loop control.

---

System Architecture

User (Streamlit UI)
|
v
Assignment Recommendation Engine
|
v
Conflict Detection Engine
|
v
Google Sheets (2-way sync)

Core Components

`app.py`

- Streamlit-based conversational UI
- Accepts mission requests
- Displays assignment recommendations and conflicts
- Integrates securely with Google Sheets using Streamlit Secrets

`assignment_engine.py`

- Filters eligible pilots and drones
- Handles normal vs urgent assignment logic
- Generates assignment recommendations

`conflict_engine.py`
Detects and explains:

- Pilot double-booking
- Drone double-booking
- Skill mismatches
- Certification mismatches
- Maintenance conflicts
- Location mismatches

Google Sheets

- Pilot Roster
- Drone Fleet
- Missions

Acts as the operational database with live read/write sync.

---

Google Sheets Integration

- Read: Pilot roster, drone fleet, mission data
- Write: Pilot status updates
- Authentication: Google Service Account
- Security: Credentials injected via Streamlit Secrets (no secrets in repo)

---

Conflict Handling

The agent proactively detects and surfaces conflicts such as:

- Overlapping pilot or drone assignments
- Drones under maintenance
- Missing required skills or certifications
- Pilot/drone location mismatches

Conflicts are clearly explained rather than silently ignored.

---

Urgent Reassignment Mode

When Urgent Assignment is enabled:

- Strict constraints are relaxed
- Best-possible assignments are suggested
- All conflicts and risks are explicitly listed
- Final decisions remain with the user

This mirrors real-world operational escalation workflows.

---

Technology Stack

- Frontend: Streamlit
- Backend: Python
- Data Processing: Pandas
- Integration: Google Sheets API
- Hosting: Streamlit Cloud

---

Running Locally (Optional)

```bash
pip install -r requirements.txt
streamlit run app.py
```
