"""S13, Chapter 8, fig:men-forecast-and-find. Forecast and find for germanium, from data/S13/mendeleev-1871/extract/forecasts.csv."""

import csv
from pathlib import Path

from _s13 import page

from chb.figlib import FULL, figure, tint

with open(Path(__file__).resolve().parents[2] / "data/S13/mendeleev-1871/extract/forecasts.csv", encoding="utf-8", newline="") as _f:
    ROWS = [(float(r["forecast"]), float(r["found"]), r["forecast"], r["found"], r["unit"]) for r in csv.DictReader(_f) if r["symbol"] == "Ge"]
WORDS = ("mass of an atom", "density", "density of the oxide", "the chloride boils at", "density of the chloride")
OFF = [100 * (a - b) / b for a, b, *_ in ROWS]
assert [f"{v:.1f}" for v in OFF] == ["-0.4", "0.6", "-0.1", "4.7", "0.7"]


@figure("s13-08-forecast-and-find", size=(FULL, 2.5), kind="graph",
        alt="A table with five rows. Mass 72, found 72.3. Density 5.5, found 5.469. Density of the oxide 4.7, found 4.703. The chloride boils at 90 "
            "degrees, found 86 degrees. Density of the chloride 1.9, found 1.887. Bars on the right: minus 0.4, plus 0.6, minus 0.1 and plus "
            "0.7 percent. The boiling point is 4 degrees too high.")
def both(c):
    page(c, FULL, 2.5)
    zero, k = 11.0, 2.0
    for x, t in ((5.6, "forecast"), (7.9, "found")):
        c.text((x, 5.9), rf"\textbf{{{t}}}", size="footnotesize")
    c.text((zero, 5.9), r"\textbf{off by}", size="footnotesize")
    c.segment((0.1, 5.5), (13.3, 5.5), color="ink", width=0.8)
    for i, ((_, _, a, b, unit), off, words) in enumerate(zip(ROWS, OFF, WORDS, strict=True)):
        y = 4.95 - 1.0 * i
        u = "" if not unit else r"\ ^\circ\mathrm{C}" if "C" in unit else r"\ \mathrm{g/cm^3}"
        c.text((0.1, y), words, pos="right", gap=0, size="footnotesize")
        c.label((5.6, y), a + u, pos="center", size="footnotesize")
        c.label((7.9, y), b + u, pos="center", size="footnotesize")
        if "C" in unit:
            c.text((zero, y), "4 °C", size="footnotesize")
        else:
            c.path([(zero, y - 0.2), (zero + k * off, y - 0.2), (zero + k * off, y + 0.2), (zero, y + 0.2)], closed=True, color="#0F6868", width=0.8, fill=tint("#0F6868", 0.5))
            c.label((zero + k * off, y), rf"{off:+.1f}\,\%".replace("-", "-"), pos="right" if off > 0 else "left", size="footnotesize", gap=3)
    c.segment((zero, 5.4), (zero, 2.35), color="muted", width=0.8)
    c.segment((zero, 1.55), (zero, 0.55), color="muted", width=0.8)
