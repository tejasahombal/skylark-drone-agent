import gspread
import pandas as pd
from google.oauth2.service_account import Credentials
from datetime import datetime

# ==============================
# Google Sheets Authentication
# ==============================

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

# Load service account credentials
creds = Credentials.from_service_account_file(
    "service_account.json",
    scopes=SCOPES
)

# Authorize gspread client
client = gspread.authorize(creds)

# ==============================
# Open Google Sheets
# ==============================

pilot_sheet = client.open("pilot_roster").sheet1
drone_sheet = client.open("drone_fleet").sheet1
mission_sheet = client.open("missions").sheet1

# ==============================
# Read data into DataFrames
# ==============================

pilot_df = pd.DataFrame(pilot_sheet.get_all_records())
drone_df = pd.DataFrame(drone_sheet.get_all_records())
mission_df = pd.DataFrame(mission_sheet.get_all_records())

print("\n===== PILOT ROSTER =====")
print(pilot_df)

print("\n===== DRONE FLEET =====")
print(drone_df)

print("\n===== MISSIONS =====")
print(mission_df)

# ==============================
# WRITE TEST: Update Pilot Status
# ==============================

def update_pilot_status(pilot_id, new_status):
    """
    Updates the status of a pilot in Google Sheets.
    """
    records = pilot_sheet.get_all_records()
    status_col = pilot_sheet.find("status").col

    for row_index, row in enumerate(records, start=2):  # row 1 = header
        if str(row["pilot_id"]) == str(pilot_id):
            pilot_sheet.update_cell(row_index, status_col, new_status)
            return f"✅ Pilot {pilot_id} status updated to '{new_status}'"

    return "❌ Pilot ID not found"

# ==============================
# TEST WRITE OPERATION
# ==============================

if __name__ == "__main__":
    result = update_pilot_status("P001", "On Leave")
    print("\nWRITE TEST RESULT:")
    print(result)
