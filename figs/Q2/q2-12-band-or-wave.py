"""Q2, Chapter 12, fig:err-band-wave. Three computed waves of carbon monoxide between two measured numbers: the band and the wave of a perfect spring."""
import csv
import os
from pathlib import Path

from _q2_12 import FULL, HF, HYBRID, INK, SLOPE, computed, figure, frame, lines, num, page

ROOT = Path(os.environ.get("Q2_M12", Path(__file__).resolve().parents[2] / "data" / "Q2"))
FILE = next(p for p in (ROOT / "waves-small" / "extract" / "waves.csv", ROOT / "waves-small" / "waves.csv") if p.exists())
with open(FILE, newline="", encoding="utf-8") as h:
    WAVE = {r["method"]: float(r["wave_per_cm"]) for r in csv.DictReader(h) if (r["set"], r["structure"]) == ("def2-tzvp", "carbon-monoxide")}
BAND, SPRING = 2143.23, 2169.81                    # Huber and Herzberg: the step from 0 to 1, and the wave of the perfect spring
for k, v in WAVE.items():
    print(k, v, "against the band", round(v - BAND, 1), "against the spring", round(v - SPRING, 1))


@figure("q2-12-band-or-wave", size=(FULL, 2.6), kind="graph", alt="TODO")
def chart(c):
    page(c, FULL, 2.6)
    low, top = 100 * int((min(BAND, *WAVE.values()) - 90) / 100), 50 * int(max(WAVE.values()) / 50 + 1.6)
    f = frame(c, (low, top), (0, 3.6), (2.2, 1.0, 13.1, 5.3))
    f.axes("", "", xticks=tuple(range(low, top + 1, 100)), yticks=(), over=0)
    c.segment(f(BAND, 0), f(BAND, 3.6), color=INK, width=1.6)
    c.segment(f(SPRING, 0), f(SPRING, 3.6), color=INK, width=1.6, dash="dashed")
    lines(c, f(BAND, 0)[0] - 0.1, 6.1, "the band", num(BAND, 0), pos="left", size="footnotesize")
    lines(c, f(SPRING, 0)[0] + 0.1, 6.1, "the perfect spring", num(SPRING, 0), pos="right", size="footnotesize")
    for y, (k, col) in zip((3, 2, 1), (("HF", HF), ("PBE", SLOPE), ("B3LYP", HYBRID))):
        lines(c, 0.2, f(0, y)[1], k, pos="right", color=col)
        v = WAVE[k]
        c.segment(f(SPRING, y), f(v, y), color=col, width=1.0, dash="dashed")
        computed(c, f(v, y), col)
        side = "right" if v > SPRING else "left"
        lines(c, f(v, y)[0] + (0.2 if v > SPRING else -0.2), f(0, y)[1], num(v, 0) + f" ({num(v - SPRING, 0, sign=True)})", pos=side, color=col, size="footnotesize")
    lines(c, 7.6, 0.2, "wavenumber, 1/cm", size="footnotesize")
