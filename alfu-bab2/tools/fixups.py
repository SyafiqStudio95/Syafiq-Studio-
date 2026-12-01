"""Hand fixes make_edl.py cannot express (backwards splice, tight word boundaries). Run after make_edl.py."""
import json
FIX = {1.44: dict(**{"in": 1.41}), 29.90: dict(out=32.63), 33.86: dict(**{"in": 33.83}, out=36.56),
       64.45: dict(**{"in": 64.40}, out=69.96), 75.36: dict(**{"in": 75.31}, out=77.56), 73.35: dict(**{"in": 73.30}, out=74.42),
       105.66: dict(**{"in": 105.64}), 148.42: dict(out=150.42), 150.46: dict(**{"in": 150.42})}
E = json.load(open("edit.json"))
for s in E["edl"]:
    s.update(FIX.get(s["a"], {}))
E["tail"]["dur"] = 1.0
json.dump(E, open("edit.json", "w"), ensure_ascii=False, indent=1)
print("A-roll", round(sum(s["out"] - s["in"] for s in E["edl"]), 2), "+ tail", E["tail"]["dur"])
