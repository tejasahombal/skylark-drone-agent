from conflict_engine import detect_all_conflicts

# -----------------------------
# Helpers
# -----------------------------

def normalize_list(text):
    return [t.strip().lower() for t in text.split(",")]


# -----------------------------
# Pilot Selection
# -----------------------------

def get_eligible_pilots(pilot_df, mission):
    eligible = []

    mission_skills = normalize_list(mission["required_skills"])

    for _, pilot in pilot_df.iterrows():
        if pilot["status"] != "Available":
            continue

        pilot_skills = normalize_list(pilot["skills"])

        if all(skill in pilot_skills for skill in mission_skills):
            eligible.append(pilot)

    return eligible


# -----------------------------
# Drone Selection
# -----------------------------

def get_eligible_drones(drone_df):
    eligible = []

    for _, drone in drone_df.iterrows():
        if drone["status"] != "Maintenance":
            eligible.append(drone)

    return eligible


# -----------------------------
# Recommendation Engine
# -----------------------------

def recommend_assignment(pilot_df, drone_df, mission, missions_df, urgent=False):
    recommendations = []

    pilots = get_eligible_pilots(pilot_df, mission)
    drones = get_eligible_drones(drone_df)

    for pilot in pilots:
        for drone in drones:
            conflicts = detect_all_conflicts(pilot, drone, mission, missions_df)

            if not conflicts:
                recommendations.append({
                    "pilot_id": pilot["pilot_id"],
                    "drone_id": drone["drone_id"],
                    "conflicts": []
                })
            elif urgent:
                recommendations.append({
                    "pilot_id": pilot["pilot_id"],
                    "drone_id": drone["drone_id"],
                    "conflicts": conflicts
                })

    return recommendations
