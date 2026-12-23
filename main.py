"""Kitchen Perfumery inspired-by sandalwood formula by Lime.

Champion scene: a linen shirt after rain, creamy sandalwood over dry
leather; validation checks the 100g total and required sections.
"""

import os
from pathlib import Path

TITLE = "Linen Shirt After Rain: 100g, 20% Creamy Sandalwood"
AMOUNTS = [0.40, 0.05, 0.45, 1.30, 1.50, 0.10, 0.20, 4.40, 2.60, 1.10, 3.40, 1.30, 1.20, 0.70, 0.50, 0.30, 0.20, 0.30, 80.00]
EXPECTED_TOTAL = 100.00
ENTRY = """Linen Shirt After Rain — inspired-by sandalwood, 100g at 20%
TOP (0.90g): cardamom EO 0.40; violet leaf absolute 0.05; bergamot FCF 0.45.
HEART (3.10g): alpha-ionone (iris) 1.30; Hedione 1.50; orris butter 0.10; cypriol (papyrus) 0.20.
BASE (16.00g): Sandalore 4.40; Javanol 2.60; Ebanol 1.10; Iso E Super 3.40; Ambroxan 1.30; Virginia cedarwood 1.20; Suederal leather 0.70; Haitian vetiver 0.50; coumarin 0.30; vanillin 0.20; Galaxolide 0.30.
DILUTION: concentrate 20.00g + perfumer's alcohol 80.00g = 100.00g, 20% parfum.
METHOD: 1) Amber glass, 0.01g scale. 2) Dissolve powders in alcohol (warm-water bath, no flame). 3) Add base, heart, top; shake 1 minute. 4) Macerate dark/cool 21 days, shaking daily week one, then weekly; rest 48h, filter if cloudy.
WEAR: creamy sandalwood and iris, dry leather underneath, cardamom at the collar.
PATCH TEST: pea-size dab inside elbow, wait 24–48h; skip if red/itchy. Avoid eyes/broken skin; flammable; check IFRA limits before scaling."""

def main():
    assert abs(sum(AMOUNTS) - EXPECTED_TOTAL) < 0.005, sum(AMOUNTS)
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    for word in ("TOP", "HEART", "BASE", "DILUTION", "PATCH TEST"):
        assert word in ENTRY
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(TITLE, len(ENTRY), "chars; total", round(sum(AMOUNTS), 2), "g")

if __name__ == "__main__":
    main()
