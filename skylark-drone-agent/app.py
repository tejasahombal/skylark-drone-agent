import streamlit as st
import pandas as pd
import gspread
from google.oauth2.service_account import Credentials
from assignment_engine import recommend_assignment

# -----------------------------
# Page Setup
# -----------------------------

st.set_page_config(page_title="Drone Operations Coordinator AI", layout="wide")
st.title("🚁 Drone Operations Coordinator AI")

# -----------------------------
# Google Sheets Connection
# -----------------------------

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

creds = Credentials.from_service_account_info(
    st.secrets["gcp_service_account"],
    scopes=SCOPES
)

client = gspread.authorize(creds)

pilot_sheet = client.open("pilot_roster").sheet1
drone_sheet = client.open("drone_fleet").sheet1
mission_sheet = client.open("missions").sheet1

pilot_df = pd.DataFrame(pilot_sheet.get_all_records())
drone_df = pd.DataFrame(drone_sheet.get_all_records())
mission_df = pd.DataFrame(mission_sheet.get_all_records())

# -----------------------------
# UI
# -----------------------------

st.subheader("📌 Assignment Request")

mission_id = st.text_input("Enter Project ID (e.g. PRJ001)")
urgent = st.checkbox("Urgent assignment (allow reassignment)")

if st.button("Find Assignment"):
    mission_row = mission_df[mission_df["project_id"] == mission_id]

    if mission_row.empty:
        st.error("❌ Project ID not found")
    else:
        mission = mission_row.iloc[0]

        results = recommend_assignment(
            pilot_df,
            drone_df,
            mission,
            mission_df,
            urgent=urgent
        )

        if not results:
            st.warning("⚠️ No suitable assignments found")
        else:
            st.success(f"Found {len(results)} recommendation(s)")

            for r in results:
                st.markdown("---")
                st.write(f"👨‍✈️ Pilot: **{r['pilot_id']}**")
                st.write(f"🚁 Drone: **{r['drone_id']}**")

                if r["conflicts"]:
                    st.warning("Conflicts:")
                    for c in r["conflicts"]:
                        st.write(f"- {c}")
                else:
                    st.success("✅ No conflicts")

