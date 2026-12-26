"""P5, Chapter 4, fig:shk-five. The C=O bands of five substances from data/A2/chemotion-ir, one above the other."""

import re

from _p5_04 import FULL, GREY, ROOT, SHAKE, Frame, across, figure, page, say, says

H = 3.3
RECORDS = (("phenol-diester-375606", "an ester of a phenol", 1762), ("dimethyl-ester-313335", "an ester with two groups", 1727), ("amino-ester-468524", "an ester with nitrogen", 1703),
           ("ketone-on-ring-712450", "a ketone on a ring", 1676), ("enal-497861", "an aldehyde beside a C=C", 1669))


def record(name):
    """The points of a file of the collection: wavenumber and share of the light that is left."""
    head, ys, on = {}, [], False
    with open(ROOT / "data" / "A2" / "chemotion-ir" / "extract" / (name + ".dx"), encoding="utf-8") as f:
        for row in f:
            if row.startswith("##"):
                key, _, value = row[2:].strip().partition("=")
                head[key], on = value, key == "XYDATA"
            elif on:
                ys += [int(t) for t in re.findall(r"[+-]\d+", row)]
    a, b, k = float(head["FIRSTX"]), float(head["LASTX"]), float(head["YFACTOR"])
    return [(a + (b - a) * j / (len(ys) - 1), y * k) for j, y in enumerate(ys)]


@figure("p5-04-same-group-five-molecules", size=(FULL, H), kind="spectrum",
        alt="Five measured infrared spectra between 1600 and 1850 per centimetre, one above the other. Each has one deep valley of the C=O group. From top to bottom the deepest points stand at 1762, 1727, 1703, 1676 and 1669.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (1600, 1850), (0, 5.2), (4.7, 1.25, 12.9, 8.0))
    across(c, f, (1600, 1650, 1700, 1750, 1800, 1850), "wavenumber, cm⁻¹")
    for k, (name, words, middle) in enumerate(RECORDS):
        pts = [p for p in record(name) if 1600 <= p[0] <= 1850]
        low, high = min(y for _, y in pts), max(y for _, y in pts)
        at = min(pts, key=lambda p: p[1])
        assert abs(at[0] - middle) < 3, (name, at)
        base = 4.15 - k
        c.path([f(x, base + 0.85 * (y - low) / (high - low)) for x, y in pts], color=SHAKE, width=1.3)
        c.segment(f(at[0], 0), f(at[0], base), color=GREY, width=0.6, dash="dotted")
        say(c, 0.1, f(1600, base + 0.72)[1], words, size="small")
        say(c, 0.1, f(1600, base + 0.36)[1], str(middle), color=SHAKE)
    says(c, 4.7, 0.25, "measured, each curve with its own height", pos="right")
