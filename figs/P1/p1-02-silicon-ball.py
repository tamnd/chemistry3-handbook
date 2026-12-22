"""P1, Chapter 2, fig:mol-silicon-ball. What was measured on the ball of silicon, and what came out."""

import csv
import math
from pathlib import Path

from _p1_02 import EURO1, MARK, tint

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them
ROWS = {r["quantity"]: float(r["S5c"]) for r in csv.DictReader(
    Path("data/P1/silicon-cell/extract/two-spheres.csv").read_text().splitlines())}
WIDE = (6 * ROWS["V"] / math.pi) ** (1 / 3) * 10          # mm
assert f"{WIDE:.1f}" == "93.7" and f"{ROWS['m']:.1f}" == "999.7" and f"{ROWS['V']:.1f}" == "430.9"
assert f"{ROWS['a'] / 1000:.4f}" == "0.5431" and f"{ROWS['M']:.3f}" == "27.977"
CARDS = (("laser light", "how wide?", "93.7 mm", -5.4, 1.35), ("a balance", "how heavy?", "999.7 g", -5.4, -1.35),
         ("X-rays", "how long is a cell?", "0.5431 nm", 5.4, 1.35),
         ("a mass spectrometer", "how heavy is one atom?", "27.977 u", 5.4, -1.35))


@figure("p1-02-silicon-ball", size=(FULL, 2.75), kind="drawing",
        alt="A shining ball of silicon in the middle, with four cards around it. Laser light: how wide? 93.7 mm. A "
            "balance: how heavy? 999.7 g. X-rays: how long is a cell? 0.5431 nm. A mass spectrometer: how heavy is one "
            "atom? 27.977 u. A thin line around the ball is a skin of oxide, about 2 nm.")
def silicon_ball(c):
    r = 1.55
    for k in range(9):                                     # the light on the ball, from its edge to the bright spot
        t = k / 8
        c.circle((-0.5 * t, 0.55 * t), r * (1 - 0.8 * t), fill=tint("#475569", 0.25 + 0.7 * t), color="none", width=0)
    c.circle((0, 0), r, fill="none", color=EURO1, width=1.4)
    for tool, ask, value, x, y in CARDS:
        s = math.copysign(1, x)
        c.rounded_rect(x - 2.3, y - 0.95, x + 2.3, y + 0.95, 0.1, width=0.7, fill="white", color="muted")
        c.text((x, y + 0.56), tool, color=MARK)
        c.text((x, y), ask)
        c.text((x, y - 0.56), value)
        end = (s * r * 0.93, y * 0.48)
        c.arrow((s * 3.08, y * 0.8), (end[0] + s * 0.12, end[1]), color=MARK, width=0.9)
    c.segment((0.0, -r - 0.03), (0.0, -2.05), color=EURO1, width=0.8)
    c.text((0, -2.1), "oxide, 2 nm", pos="below", gap=0, color=EURO1)
