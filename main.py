import os
from pathlib import Path

TITLE = "Saddle Shop at Dawn: 100g of 20% Sandalwood-Leather"
AMOUNTS = [0.45, 0.05, 0.50, 1.20, 1.50, 0.10, 0.20, 4.50, 2.50, 1.00, 3.50, 1.20, 1.30, 0.80, 0.40, 0.30, 0.20, 0.30, 80.00]
EXPECTED_TOTAL = 100.00
ENTRY = """Saddle Shop at Dawn — inspired-by sandalwood, 100g at 20%
TOP (1.00g): cardamom EO 0.45; violet leaf absolute 0.05; bergamot FCF 0.50.
HEART (3.00g): alpha-ionone (iris powder) 1.20; Hedione 1.50; orris butter 0.10; jasmine absolute 0.20.
BASE (16.00g): Sandalore 4.50; Javanol 2.50; Ebanol 1.00; Iso E Super 3.50; Ambroxan 1.20; Virginia cedarwood 1.30; Suederal leather accord 0.80; Haitian vetiver 0.40; coumarin 0.30; vanillin 0.20; Galaxolide 0.30.
DILUTION: concentrate 20.00g + perfumer's alcohol 80.00g = 100.00g, 20% parfum.
METHOD: In amber glass (0.01g scale), dissolve Ambroxan, coumarin, vanillin in the alcohol; add base, heart, then top. Shake 1 minute. Macerate dark/cool 14 days, shaking daily week one, rest 7 more days; filter only if cloudy.
WEAR: dry saddle leather over creamy sandalwood, cardamom bright at the collar.
PATCH TEST: pea-size dab inside elbow, wait 24h; do not wear if red/itchy. Avoid eyes/broken skin; flammable; check supplier IFRA limits before scaling."""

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
