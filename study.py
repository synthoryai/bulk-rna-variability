"""Recompute the blind-panel draw, reference gates and conditional scores."""
import json
from collections import Counter
from hashlib import sha256
from statistics import median
from math import isfinite


def label(row):
    if not row["background_available"]:
        return "U", "missing_background"
    if min(row["rho"], row["rho_alt"]) < .35:
        return "U", "weak_agreement"
    if row["primary"] != row["alternate"]:
        return "U", "unstable"
    if row["primary"] == "U":
        return "U", "no_dominance"
    return row["primary"], "resolved"


def panel(block, tissue):
    pool = block["eligible"]
    rows = block["measurements"]
    if len(set(pool)) != len(pool) or len(rows) != 48:
        raise ValueError("Invalid gene inventory")
    def ordering(gene):
        return sha256(f"Study27|select|{tissue}|{gene}".encode()).digest()
    if set(sorted(pool, key=ordering)[:48]) != {r["gene"] for r in rows}:
        raise ValueError("Frozen selection mismatch")
    if len({r["case"] for r in rows}) != 48:
        raise ValueError("Repeated case")
    outcomes = Counter()
    reasons = Counter()
    hits = Counter()
    for i, r in enumerate(sorted(rows, key=lambda r:(r["iqr"], r["case"]))):
        if (any(r[k] not in ("C","W","U") for k in ("primary","alternate")) or
            any(r[k] not in ("C","W") for k in ("synthory","plain")) or
            any(not -1 <= r[k] <= 1 for k in ("rho","rho_alt")) or
            not isfinite(r["iqr"]) or r["iqr"] < 0 or type(r["background_available"]) is not bool):
            raise ValueError("Invalid panel measurement")
        ref, reason = label(r)
        outcomes[ref] += 1
        reasons[reason] += 1
        if ref != "U":
            for name, guess in (("iqr","C" if i<24 else "W"), ("synthory",r["synthory"]),
                                ("plain",r["plain"]),("constant","W")):
                hits[name] += int(guess == ref)
    rho = median(r["rho"] for r in rows)
    gate = min(outcomes["C"], outcomes["W"]) >= 5 and rho >= .4
    return dict(eligible=len(pool), offered=len(rows), resolved=48-outcomes["U"],
                composition=outcomes["C"], within_lineage=outcomes["W"], unresolved=outcomes["U"],
                reason_counts=dict(reasons), median_rho=rho, gate=gate,
                any_weak=sum(min(r["rho"],r["rho_alt"])<.35 for r in rows), conditional_hits=dict(hits))


def run(files, progress):
    results = {}
    for i, name in enumerate(("marrow","blood"), 1):
        results[name] = panel(json.loads(files[name+".json"].read_text(encoding="utf8")), name)
        progress(i/2, f"{i*48}/96 gene comparisons")
    both = list(results.values())
    results["combined"] = {k:sum(d[k] for d in both) for k in ("resolved","unresolved","offered","any_weak")}
    results["combined"]["weak_first"] = sum(d["reason_counts"]["weak_agreement"] for d in both)
    results["decision"] = "Coverage only" if not all(x["gate"] for x in both) else "Eligible for comparison"
    return results
