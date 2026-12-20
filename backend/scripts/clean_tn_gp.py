import csv, re

SRC = "backend/data/tn_gp_lgd.csv"
DST = "backend/data/tn_gp_lgd_clean.csv"

def split_code_name(val: str):
    """Input like 'Ariyalur(560)' -> ('560', 'Ariyalur')"""
    if not val:
        return "", ""
    val = val.strip()
    m = re.match(r"^(.*)\((\d+)\)\s*$", val)
    if m:
        return m.group(2).strip(), m.group(1).strip()
    return "", val

rows_out = []
with open(SRC, newline="", encoding="utf-8-sig", errors="ignore") as f:
    # Skip preamble lines until header
    lines = f.readlines()

header_idx = None
for i, line in enumerate(lines):
    if line.startswith("S.No.,State Name,"):
        header_idx = i
        break

if header_idx is None:
    raise SystemExit("Header row not found")

reader = csv.DictReader(lines[header_idx:])

for r in reader:
    state = (r.get("State Name") or "").strip()
    if state.lower() != "tamil nadu":
        continue

    district_code, district_name = split_code_name(r.get("Zilla Panchayat and Equivalent", ""))
    block_code, block_name = split_code_name(r.get("Block Panchayat and Equivalent", ""))
    gp_code, gp_name = split_code_name(r.get("Gram Panchayat & Equivalent", ""))

    rows_out.append({
        "gp_code": gp_code,
        "gp_name": gp_name,
        "block_code": block_code,
        "block_name": block_name,
        "district_code": district_code,
        "district_name": district_name,
        "state_code": "TN",
        "pesa_flag": "false",
        "population": "",
        "households": "",
        "latitude": "",
        "longitude": "",
    })

fields = [
    "gp_code","gp_name","block_code","district_code","state_code",
    "pesa_flag","population","households","latitude","longitude",
    "district_name","block_name"
]

with open(DST, "w", newline="", encoding="utf-8") as out:
    w = csv.DictWriter(out, fieldnames=fields)
    w.writeheader()
    for row in rows_out:
        w.writerow({k: row.get(k, "") for k in fields})

print(f"Extracted {len(rows_out)} Tamil Nadu GPs -> {DST}")
