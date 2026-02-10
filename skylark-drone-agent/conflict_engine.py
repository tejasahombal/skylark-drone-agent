from datetime import datetime

# -----------------------------
# Utility functions
# -----------------------------

def parse_date(date_str):
    return datetime.strptime(date_str, "%Y-%m-%d")

def date_overlap(start1, end1, start2, end2):
    return start1 <= end2 and start2 <= end1


# -----------------------------
# Pilot Conflicts
# -----------------------------

def check_pilot_conflicts(pilot, mission, missions_df):
    conflicts = []

    if pilot["status"] != "Available":
        conflicts.append("Pilot is not available")

    current_assignment = pilot.get("current_assignment", "")
    if current_assignment:
        assigned = missions_df[missions_df["project_id"] == current_assignment]

        if not assigned.empty:
            m = assigned.iloc[0]
            if date_overlap(
                parse_date(m["start_date"]),
                parse_date(m["end_date"]),
                parse_date(mission["start_date"]),
                parse_date(mission["end_date"]),
            ):
                conflicts.append("Pilot is assigned to an overlapping project")

    return conflicts


# -----------------------------
# Skill & Certification Conflicts
# -----------------------------

def check_skill_cert_mismatch(pilot, mission):
    conflicts = []

    pilot_skills = [s.strip().lower() for s in pilot["skills"].split(",")]
    mission_skills = [s.strip().lower() for s in mission["required_skills"].split(",")]

    for skill in mission_skills:
        if skill not in pilot_skills:
            conflicts.append(f"Missing skill: {skill}")

    pilot_certs = [c.strip().lower() for c in pilot["certifications"].split(",")]
    mission_certs = [c.strip().lower() for c in mission["required_certs"].split(",")]

    for cert in mission_certs:
        if cert not in pilot_certs:
            conflicts.append(f"Missing certification: {cert}")

    return conflicts


# -----------------------------
# Drone Conflicts
# -----------------------------

def check_drone_conflicts(drone, mission, missions_df):
    conflicts = []

    if drone["status"] == "Maintenance":
        conflicts.append("Drone is under maintenance")

    current_assignment = drone.get("current_assignment", "")
    if current_assignment:
        assigned = missions_df[missions_df["project_id"] == current_assignment]

        if not assigned.empty:
            m = assigned.iloc[0]
            if date_overlap(
                parse_date(m["start_date"]),
                parse_date(m["end_date"]),
                parse_date(mission["start_date"]),
                parse_date(mission["end_date"]),
            ):
                conflicts.append("Drone is assigned to an overlapping project")

    return conflicts


# -----------------------------
# Location Conflicts
# -----------------------------

def check_location_mismatch(pilot, drone, mission):
    conflicts = []

    if pilot["location"].lower() != mission["location"].lower():
        conflicts.append("Pilot location mismatch")

    if drone["location"].lower() != mission["location"].lower():
        conflicts.append("Drone location mismatch")

    return conflicts


# -----------------------------
# Master Conflict Detector
# -----------------------------

def detect_all_conflicts(pilot, drone, mission, missions_df):
    conflicts = []

    conflicts += check_pilot_conflicts(pilot, mission, missions_df)
    conflicts += check_skill_cert_mismatch(pilot, mission)
    conflicts += check_drone_conflicts(drone, mission, missions_df)
    conflicts += check_location_mismatch(pilot, drone, mission)

    return conflicts
