import os
from pathlib import Path

TITLE = "Cardamom Over Cedar Shavings: 100g, Green and Dry"
AMOUNTS = [0.70, 0.10, 0.40, 0.20, 1.00, 1.40, 0.05, 0.15, 4.00, 2.20, 1.20, 3.80, 1.40, 1.60, 0.60, 0.60, 0.20, 0.10, 0.30, 80.00]
EXPECTED_TOTAL = 100.00
ENTRY = """Cardamom Over Cedar Shavings — inspired-by sandalwood, 100g at 20%
TOP (1.40g): cardamom EO 0.70; violet leaf absolute 0.10; bergamot FCF 0.40; elemi resinoid 0.20.
HEART (2.60g): alpha-ionone (iris) 1.00; Hedione 1.40; orris butter 0.05; cypriol (papyrus facet) 0.15.
BASE (16.00g): Sandalore 4.00; Javanol 2.20; Ebanol 1.20; Iso E Super 3.80; Ambroxan 1.40; Virginia cedarwood 1.60; Suederal leather accord 0.60; Haitian vetiver 0.60; coumarin 0.20; vanillin 0.10; Galaxolide 0.30.
DILUTION: concentrate 20.00g + perfumer's alcohol 80.00g = 100.00g, 20% parfum.
METHOD: Amber glass, 0.01g scale: dissolve powders in alcohol, add base, heart, top last. Shake 1 minute. Macerate dark/cool 14 days, shaking daily week one; rest 7 days. Strip-test day 7 and 21.
WEAR: green spice over pencil-cedar and warm sandalwood, white shirt in heat.
PATCH TEST: pea-size dab inside elbow, wait 24h; skip if red/itchy — spice-forward top. Avoid eyes/broken skin; flammable; check IFRA limits."""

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
