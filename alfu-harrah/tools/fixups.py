"""Hand fixes make_edl.py cannot express. This edit needs none: every cut sits on a measured pause."""
import json
E = json.load(open("edit.json"))
E["tail"]["dur"] = 1.0
json.dump(E, open("edit.json", "w"), ensure_ascii=False, indent=1)
print("A-roll", round(sum(s["out"] - s["in"] for s in E["edl"]), 2), "+ tail", E["tail"]["dur"])
