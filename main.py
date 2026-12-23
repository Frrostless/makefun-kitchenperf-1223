import os
from pathlib import Path

TITLE = "Iris in a Cashmere Coat: 100g, Cream Over Sandalwood"
AMOUNTS = [0.35, 0.05, 0.40, 1.70, 1.10, 1.20, 0.20, 4.50, 2.80, 0.80, 3.00, 1.00, 0.90, 0.50, 0.30, 0.40, 0.30, 0.50, 80.00]
EXPECTED_TOTAL = 100.00
ENTRY = """Iris in a Cashmere Coat — inspired-by sandalwood, 100g at 20%
TOP (0.80g): cardamom EO 0.35; violet leaf absolute 0.05; bergamot FCF 0.40.
HEART (4.20g): alpha-ionone 1.70; methyl ionone gamma 1.10; Hedione 1.20; orris butter 0.20.
BASE (15.00g): Sandalore 4.50; Javanol 2.80; Ebanol 0.80; Iso E Super 3.00; Ambroxan 1.00; Virginia cedarwood 0.90; Suederal leather accord 0.50; Haitian vetiver 0.30; coumarin 0.40; vanillin 0.30; Galaxolide 0.50.
DILUTION: concentrate 20.00g + perfumer's alcohol 80.00g = 100.00g, 20% parfum.
METHOD: Amber glass, 0.01g scale: powders into alcohol first, stir clear, then base, heart, top. Shake 1 minute. Macerate dark/cool 21 days, shaking every other day; rest 48h, bottle. Judge in week three, when iris turns creamy.
WEAR: cool iris over warm sandalwood, leather only a whisper at the hem.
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
