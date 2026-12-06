"""Margin of the working reference (T1, baskets of 2037) for the drag comparator and the
heat-rejection illustration. Uses the repository tools as the CRZ record of 2026-11-24 does."""
from copy import deepcopy
from pathlib import Path
import sys, yaml
ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
sys.path.insert(0, str(ROOT / "tools"))
import configuration_screen as cfg, mission_closure as mc

EV = ROOT / ("01_OPTIONS_ARCHITECTURE/01-02_PROGRAMMES/01-02-01_AMPEL360/01-02-01-01_MODELS/01-02-01-01-01_eWTW/"
             "01-02-01-01-01-02_KNOT_Knowledge-Node-Register/000_General/evidence")
load = lambda p: yaml.safe_load((EV / p).read_text(encoding="utf-8"))["analysis"]
CONFIG, MISSIONS, CRUISE = (load("CFG-EWTW-AER-001/configuration.yaml"), load("MSN-EWTW-NRG-001/missions.yaml"),
                            load("CRP-EWTW-CRZ-001/cruise-points.yaml"))

def solve(tech_key, span=40.0, aspect=17, altitude=31000, speed=360, drag=None, prop=None, tech=None):
    a = deepcopy(CONFIG)
    for k, v in (drag or {}).items(): a["drag"][k]["value"] = v
    for k, v in (prop or {}).items(): a["propeller_reference"][k]["value"] = v
    ref = cfg.reference(a, MISSIONS, CRUISE["co2_metric"])
    sec = deepcopy(next(s for s in a["sections"] if s["key"] == "F5"))
    geom = cfg.section_geometry(cfg.values(a["cabin"]), sec, MISSIONS["payload"]["passengers"])
    point = deepcopy(next(p for p in CRUISE["points"] if p["key"] == "P2"))
    point["altitude_ft"]["value"], point["speed"]["value"] = altitude, speed
    wing = deepcopy(next(w for w in a["wings"] if w["key"] == "WC"))
    wing["aspect_ratio"]["value"], wing["braced"] = aspect, True
    t = deepcopy(next(x for x in a["technology"] if x["key"] == tech_key))
    for k, v in (tech or {}).items(): t[k]["value"] = v
    for _ in range(200):
        case = cfg.evaluate(a, MISSIONS, mc.Model(MISSIONS, "nominal"), CRUISE["co2_metric"], ref, geom, wing, point, t)
        if abs(case["area"] - span * span / aspect) < 1e-6: return case, ref
        wing["loading_kg_m2"]["value"] = case["takeoff"] / (span * span / aspect)

base, ref = solve("T1")
print("reference T1 margin %.1f %%, multiplier %.3f" % (100 * base["margin"], ref["propeller"]))
for ld in (15.74, 18.8, 18.87):
    c, r = solve("T1", prop={"best_lift_to_drag": ld})
    print("comparator %.2f: multiplier %.3f, margin %.1f %%, shift %+.1f points" % (ld, r["propeller"], 100 * c["margin"], 100 * (c["margin"] - base["margin"])))
for share in (0.0, 1.25):
    c, _ = solve("T1", drag={"propeller_drag_share": share})
    print("share %.2f: margin %.1f %%, shift %+.1f points" % (share, 100 * c["margin"], 100 * (c["margin"] - base["margin"])))
for eta in (0.71, 0.745, 0.80, 0.81, 0.83):
    c, _ = solve("T1", tech={"propulsor_factor": eta / 0.85})
    print("propeller %.3f: margin %.1f %%, shift %+.1f points" % (eta, 100 * c["margin"], 100 * (c["margin"] - base["margin"])))
for ratio in (1.02, 2.02, 2.27, 3.39, 3.48):
    c, _ = solve("T1", tech={"chain_mass_ratio": ratio})
    print("mass ratio %.2f: margin %.1f %%, shift %+.1f points" % (ratio, 100 * c["margin"], 100 * (c["margin"] - base["margin"])))
for eta in (0.88, 0.92, 0.938):
    c, _ = solve("T1", tech={"electric_chain_efficiency": eta})
    print("chain %.4f: margin %.1f %%, shift %+.1f points" % (eta, 100 * c["margin"], 100 * (c["margin"] - base["margin"])))
