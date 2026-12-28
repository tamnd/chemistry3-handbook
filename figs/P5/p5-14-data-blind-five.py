"""P5, Chapter 14, fig:unk-blind. Six strips of the data lab, five in infrared light and one on a plate."""

import csv

from _p5_14 import DATA, FULL, RED, figure, hcl_record, page, say, says, strip

H = 3.6


@figure("p5-14-data-blind-five", size=(FULL, H), kind="graph",
        alt="Six strips with the numbers 1 to 6. Strip 1 is deep near 730 with fine teeth at both sides. Strip 2 has large pairs of teeth from 2660 to 3060 with a hole near 2886. Strip 3 has very fine teeth with a hole near 2562. Strip 4 has lines without order. Strip 5 has large teeth from 2390 to 2790 with a hole near 2558. Strip 6 is a plate with teeth on both sides of a lamp.")
def draw(c):
    page(c, FULL, H)
    rows = (("1", "c2h2", 681, 790, range(700, 781, 20), None), ("2", "", 2658, 3060, range(2700, 3001, 100), hcl_record()),
            ("3", "n2o", 2518, 2608, range(2520, 2601, 20), None), ("4", "h2o", 3670, 4050, range(3700, 4001, 100), None),
            ("5", "hbr", 2380, 2800, range(2400, 2701, 100), None))
    for k, (name, gas, low, high, ticks, trace) in enumerate(rows):
        strip(c, gas, 8.1 - 1.47 * k, 0.9, low, high, ticks, name, trace=trace, strips=["1"] if trace is None else None)
    with open(DATA / "rasetti-1929" / "extract" / "darkness.csv", encoding="utf-8") as f:
        plate = [(1.538 * (int(r["px"]) - 313.9), float(r["grey"])) for r in csv.DictReader(f) if r["gas"] == "O2"]
    plate = [(v, g) for v, g in plate if abs(v) < 165]
    dark = max(g for _, g in plate)
    x = strip(c, "", 0.75, 0.9, -165, 165, range(-100, 101, 50), "6", trace=[])
    c.path([(x(v), 0.75 + 0.9 * (dark - g) / dark) for v, g in plate], width=0.7)
    say(c, x(-160), 1.45, "Raman light", color=RED, size="footnotesize")
    says(c, 13.4, 0.12, "measured: strip 6 is the darkness of a plate")
