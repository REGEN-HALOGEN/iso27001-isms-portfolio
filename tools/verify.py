"""Check the synthetic release and rebuild its GitHub reading views with --render."""
import csv
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def require(test, message):
    if not test:
        raise ValueError(message)


def table(path, key):
    with (root / path).open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    index = {row[key]: row for row in rows}
    require(len(rows) == len(index), f"Duplicate {key} in {path}")
    for row in rows:
        require(None not in row and all(row.values()), f"Missing field: {row}")
    return index


assets = table("02-risk/assets.csv", "Asset")
risks = table("02-risk/register.csv", "Risk")
plans = table("02-risk/treatments.csv", "Risk")
controls = table("03-controls/applicability.csv", "Control")
suppliers = table("05-operations/suppliers.csv", "ID")
tests = table("06-assurance/checklist.csv", "Test")
actions = table("06-assurance/corrective-actions.csv", "Finding")
evidence = (root / "05-operations/evidence.md").read_text(encoding="utf-8")
records = set(re.findall(r"^## (E\d+) ", evidence, re.M))
themes = {5: ("Organizational", 37), 6: ("People", 8),
          7: ("Physical", 14), 8: ("Technological", 34)}
expected = {f"A.{t}.{n}" for t, (_, size) in themes.items() for n in range(1, size+1)}
require(controls.keys() == expected, "Unexpected Annex A identifiers")
require(set(plans) == set(risks), "Unmapped risk or treatment")
require(len({p["Plan"] for p in plans.values()}) == len(plans), "Duplicate plan")
require(set(assets) == {a for r in risks.values() for a in r["Assets"].split()}, "Asset coverage")
require(all(re.fullmatch("[HML]{3}", a["CIA"]) for a in assets.values()), "CIA rating")
for key, r in risks.items():
    p = plans[key]
    for field in ("Inherent", "Current", "Target"):
        lhood, impact = (int(r[field + suffix]) for suffix in (" L", " I"))
        require(1 <= lhood <= 5 and 1 <= impact <= 5, key)
        require(lhood * impact == int(r[field]), f"{key} {field}")
    score = int(r["Current"])
    band = next(b for top, b in [(4,"Low"),(9,"Moderate"),(15,"High"),(25,"Critical")] if score <= top)
    require(band == r["Band"] and p["Target"] == r["Target"], key)
    require(p["Owner"] == r["Owner"] and r["Record"] in records, key)
    require(p["Baseline record"] in records, key)
    for cid in p["Key controls"].split():
        require(key in controls[cid]["Risks"].split(), f"{key} missing from {cid}")
for cid, c in controls.items():
    if c["Decision"] == "Excluded":
        require(c["Status"] == "N/A" and c["Risks"] == c["Record"] == "-", cid)
    else:
        require(c["Decision"] == "Included" and c["Record"] in records, cid)
        require(set(c["Risks"].split()) <= set(risks), cid)
    require(len(c["Reason and measure"]) >= 50, cid)
require(Counter(c["Status"] for c in controls.values()) ==
        {"Implemented":91, "Partial":1, "N/A":1}, "Check SoA summary")
require(Counter(r["Band"] for r in risks.values()) ==
        {"Low":5, "Moderate":10, "High":1}, "Check risk summary")
for s in suppliers.values():
    timely = date.fromisoformat(s["Reviewed"]) <= date.fromisoformat(s["Review due"])
    require(timely == (s["On time"] == "Yes"), s["ID"])
require({t["Result"] for t in tests.values()} - {"Pass"} == set(actions), "Untracked finding")
for finding, action in actions.items():
    require(action["Risk"] in controls[action["Control"]]["Risks"].split(), finding)
    require(finding in (root / "06-assurance/audit-report.md").read_text(encoding="utf-8"), finding)
for path in root.rglob("*.md"):
    for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
        if not link.startswith(("https://", "#")):
            require((path.parent / link.split("#")[0]).is_file(), f"{path} -> {link}")


def view(path, lines):
    content = "\n".join(lines) + "\n"
    dest = root / path
    if "--render" in sys.argv:
        dest.write_text(content, encoding="utf-8")
    require(dest.read_text(encoding="utf-8") == content, "Stale view: " + path)


lines = ["# Risk register and treatment decisions", "",
         "Fictional case · 18 December 2026 · [Scoring rules](method.md) · [Asset inventory](assets.csv) · [Controls](../03-controls/decisions.md)", "",
         "## Current exposure", "", "Rows show likelihood. Columns show impact. Each cell lists the risks at that score.", "",
         "| L / I | 1 | 2 | 3 | 4 | 5 |", "|---|---|---|---|---|---|"]
for l in range(5, 0, -1):
    cells = [", ".join(k for k,r in risks.items() if r["Current L"] == str(l) and r["Current I"] == str(i)) or "—" for i in range(1,6)]
    lines.append(f"| **{l}** | " + " | ".join(cells) + " |")
lines += ["", "## Decisions in priority order", "", "Scores run from inherent to current to target. Dates are deadlines for open work or the next review for accepted risks."]
for k, r in sorted(risks.items(), key=lambda x: (-int(x[1]["Current"]),-int(x[1]["Current I"]))):
    p = plans[k]
    lines += ["", f"### {k} · {r['Band']} · {r['Owner']}", "", r["Scenario"], "",
              f"**{r['Inherent']} → {r['Current']} → {r['Target']}** · {r['Assets']} · {r['Loss']} · [Record {r['Record']}](../05-operations/evidence.md)", "",
              r["Current basis"] + ".", "",
              f"- **{p['Plan']} · {p['Option']}** — {p['Action']}.",
              f"- **Pass condition** — {p['Pass condition']}.",
              f"- **{p['Decision']}** · {p['Due or recheck']} · {p['Key controls']}"]
view("02-risk/decisions.md", lines)
lines = ["# All Annex A decisions", "", "Fictional case · 18 December 2026 · [Decision rules](README.md) · [CSV](applicability.csv) · [Evidence](../05-operations/evidence.md)", ""]
for t, (name, size) in themes.items():
    lines += [f"## {name} ({size})", "", "| Control and topic | Decision and owner | Why it applies or is excluded | Risk and verification |", "|---|---|---|---|"]
    for n in range(1, size+1):
        cid = f"A.{t}.{n}"
        c = controls[cid]
        lines.append(f"| **{cid}** · {c['Topic']} | {c['Decision']} · {c['Status']} · {c['Owner']} | {c['Reason and measure']} | {c['Risks']} · {c['Record']} · {c['Evidence check']} |")
    lines.append("")
view("03-controls/decisions.md", lines)
print(f"PASS: {len(assets)} assets, {len(risks)} risks, {len(plans)} plans, {len(controls)} controls, "
      f"{len(records)} evidence groups, {len(tests)} tests and {len(actions)} actions. Local links and views checked.")
