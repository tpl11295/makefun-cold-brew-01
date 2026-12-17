# The 3-Minute Barista Cold Brew Concentrate Formula — salt-pinch mechanism.
# A roaster-grade concentrate recipe: exact 1:7 ratio, exact steep, exact
# dilution, and one pro secret — a pinch of salt in the cup, which suppresses
# bitter perception instead of re-brewing the grounds.
# Gate check: entry.txt 1-180 characters, plain English, all five required
# parts present (grams, grind cue, steep time, dilution ratio, bitterness secret).
import os

TEXT = "100g coffee, coarse as breadcrumbs, + 700g cold water. Stir, steep 16 hours. Strain through paper. Dilute 1:1 with water. A pinch of salt in the cup kills bitterness."

assert 1 <= len(TEXT) <= 180, f"entry must be 1-180 chars, got {len(TEXT)}"
assert "100g" in TEXT and "700g" in TEXT, "entry must give exact grams of coffee and water"
assert "breadcrumbs" in TEXT, "entry must give a concrete grind cue"
assert "16 hours" in TEXT, "entry must give an exact steep time"
assert "1:1" in TEXT, "entry must give an exact dilution ratio"
assert "salt" in TEXT, "entry must give one pro secret against bitterness"
# Concentrate zone check (criterion 2): 100g coffee to 700g water is 1:7,
# inside the 1:5-1:8 band a roaster expects for a dilute-before-drinking brew.
assert 5 <= 700 / 100 <= 8, "coffee-to-water ratio must sit in the concentrate zone"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(f"Wrote entry.txt, {len(TEXT)} chars")
