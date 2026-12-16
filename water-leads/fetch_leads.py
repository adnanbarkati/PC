"""Build a cold-call lead list of Madinah businesses from the Google Places API (New).

Usage:  python3 fetch_leads.py [--max-requests 400] [--out madinah_leads.xlsx]
The API key is sent in the X-Goog-Api-Key header (GOOGLE_PLACES_API_KEY env var).
"""
import argparse
import os
import time

import requests
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

URL = "https://places.googleapis.com/v1/places:searchText"
FIELDS = ",".join([
    "places.id", "places.displayName", "places.primaryTypeDisplayName",
    "places.nationalPhoneNumber", "places.internationalPhoneNumber",
    "places.formattedAddress", "places.rating", "places.userRatingCount",
    "places.googleMapsUri", "places.businessStatus", "nextPageToken",
])

# Business types that buy drinking water regularly. (search text, label for the sheet)
SEGMENTS = [
    ("hotel", "Hotel"),
    ("furnished apartments", "Furnished apartments"),
    ("restaurant", "Restaurant"),
    ("cafe", "Cafe"),
    ("bakery", "Bakery"),
    ("juice shop", "Juice shop"),
    ("company office", "Office / company"),
    ("school", "School"),
    ("nursery kindergarten", "Nursery"),
    ("medical clinic", "Clinic"),
    ("pharmacy", "Pharmacy"),
    ("construction company", "Construction"),
    ("gym", "Gym"),
    ("car wash", "Car wash"),
    ("supermarket grocery", "Grocery / supermarket"),
]

# Madinah city bounding box, split into a 3x3 grid so each search returns
# different businesses (each search returns at most 60 results).
LAT_MIN, LAT_MAX = 24.38, 24.58
LNG_MIN, LNG_MAX = 39.48, 39.72
GRID = 3


def cells():
    dlat = (LAT_MAX - LAT_MIN) / GRID
    dlng = (LNG_MAX - LNG_MIN) / GRID
    for i in range(GRID):
        for j in range(GRID):
            yield {
                "low": {"latitude": LAT_MIN + i * dlat, "longitude": LNG_MIN + j * dlng},
                "high": {"latitude": LAT_MIN + (i + 1) * dlat, "longitude": LNG_MIN + (j + 1) * dlng},
            }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-requests", type=int, default=400,
                    help="hard cap on API calls (controls cost)")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "madinah_leads.xlsx"))
    args = ap.parse_args()

    key = os.environ.get("GOOGLE_PLACES_API_KEY", "placeholder")
    headers = {"Content-Type": "application/json", "X-Goog-Api-Key": key,
               "X-Goog-FieldMask": FIELDS}

    leads, calls = {}, 0
    for query, label in SEGMENTS:
        for rect in cells():
            token = None
            while True:
                if calls >= args.max_requests:
                    break
                body = {"textQuery": f"{query} in Madinah", "languageCode": "en",
                        "regionCode": "SA", "pageSize": 20,
                        "locationRestriction": {"rectangle": rect}}
                if token:
                    body["pageToken"] = token
                r = requests.post(URL, json=body, headers=headers, timeout=30)
                calls += 1
                if r.status_code != 200:
                    raise SystemExit(f"API error {r.status_code}: {r.text[:500]}")
                data = r.json()
                for p in data.get("places", []):
                    if p.get("businessStatus") not in (None, "OPERATIONAL"):
                        continue
                    if p["id"] in leads:
                        continue
                    leads[p["id"]] = {
                        "Segment": label,
                        "Business name": p.get("displayName", {}).get("text", ""),
                        "Google category": p.get("primaryTypeDisplayName", {}).get("text", ""),
                        "Phone": p.get("nationalPhoneNumber", ""),
                        "Phone (intl)": p.get("internationalPhoneNumber", ""),
                        "Address": p.get("formattedAddress", ""),
                        "Rating": p.get("rating", ""),
                        "Reviews": p.get("userRatingCount", 0),
                        "Maps link": p.get("googleMapsUri", ""),
                    }
                token = data.get("nextPageToken")
                if not token:
                    break
                time.sleep(1)
        print(f"{label}: done, {len(leads)} unique leads so far, {calls} API calls")

    write_excel(list(leads.values()), args.out)
    with_phone = sum(1 for l in leads.values() if l["Phone"])
    print(f"\nSaved {len(leads)} leads ({with_phone} with phone) to {args.out} using {calls} API calls")


def write_excel(rows, path):
    rows.sort(key=lambda r: (r["Phone"] == "", r["Segment"], -(r["Reviews"] or 0)))
    cols = ["Segment", "Business name", "Google category", "Phone", "Phone (intl)", "Address",
            "Rating", "Reviews", "Maps link", "Call status", "Interested?", "Follow-up date",
            "Contact person", "Notes"]
    widths = [20, 38, 22, 16, 18, 50, 8, 9, 30, 16, 12, 14, 20, 40]
    wb = Workbook()
    ws = wb.active
    ws.title = "Call list"
    ws.append(cols)
    head = PatternFill("solid", fgColor="1F4E78")
    for c, w in zip(ws[1], widths):
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = head
        ws.column_dimensions[c.column_letter].width = w
    for r in rows:
        ws.append([r.get(c, "") for c in cols])
        link = ws.cell(ws.max_row, 9)
        if link.value:
            link.hyperlink = link.value
            link.value = "Open in Maps"
            link.font = Font(color="0563C1", underline="single")
    status = DataValidation(type="list", formula1='"Not called,No answer,Call back,Interested,Customer,Not interested,Wrong number"')
    yesno = DataValidation(type="list", formula1='"Yes,No,Maybe"')
    ws.add_data_validation(status)
    ws.add_data_validation(yesno)
    status.add(f"J2:J{max(ws.max_row, 2)}")
    yesno.add(f"K2:K{max(ws.max_row, 2)}")
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = ws.dimensions
    wb.save(path)


if __name__ == "__main__":
    main()
