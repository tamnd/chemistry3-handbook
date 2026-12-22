"""F2, Chapter 9, fig:tlc-lab-photo-result. The spots of the photograph lane by lane, each with the bar of the ruler."""

import csv
import pathlib

from chb.figlib import FULL, figure

DATA = pathlib.Path(__file__).resolve().parents[2] / "data/F2/tlc-photo/extract"


def table(name):
    with open(DATA / f"{name}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


LINES = {r["lane"]: (int(r["front_px"]), int(r["start_px"])) for r in table("lines")}


def ratio(lane, y):
    front, start = LINES[lane]
    return (start - y) / (start - front)


MIXED = (LINES["G"][1] - 664) / (LINES["G"][1] - LINES["S"][0])      # spot a of lane G with the front of lane S
ROWS = (("high", "spot a", 0.70), ("middle", "spot b", 0.38), ("low", "spot c", 0.28))
RULER = 0.011                                                         # half a millimetre on the printed picture
assert f"{MIXED:.2f}" == "0.76"


@figure("f2-09-lab-photo-result", size=(FULL, 2.6), kind="graph",
        alt="Three small graphs with the same scale. Spot a has 0.722 in lane E, 0.714 in lane S+E and 0.734 in lane G, and 0.757 in lane G if the front is read at lane S. Spot b has 0.401, 0.412 and 0.422. Spot c has 0.301 in lane S, 0.302 and 0.313. Each bar of the ruler is 0.011 up and down.")
def photo_result(c):
    c.view(0, 2.54 * FULL, 0, 2.54 * 2.6)
    height, y0 = 4.3, 1.15
    for i, (spot, words, low) in enumerate(ROWS):
        x0 = 1.15 + 4.35 * i

        def y(v, low=low):
            return y0 + height * (v - low) / 0.07

        for j in range(4):
            v = low + 0.02 * j
            c.segment((x0, y(v)), (x0 + 3.1, y(v)), color="#CDD3D8", width=0.7)
            c.text((x0 - 0.1, y(v)), f"{v:.2f}", pos="left", gap=0, size="footnotesize")
        c.segment((x0, y0), (x0, y0 + height), width=0.9)
        found = [(r["lane"], ratio(r["lane"], int(r["cut50_px"]))) for r in table("spots") if r["spot"] == spot]
        for k, (lane, v) in enumerate(found):
            x = x0 + 0.5 + 0.8 * k
            c.segment((x, y(v - RULER)), (x, y(v + RULER)), width=1.3)
            c.circle((x, y(v)), 0.09, fill="ink", color="ink")
            c.text((x, 0.85), lane, gap=0, size="footnotesize")
            if lane == "G" and spot == "high":
                c.circle((x + 0.45, y(MIXED)), 0.09, fill="white", color="#A1381B", width=1.2)
                c.text((x + 0.25, y(MIXED) + 0.02), "wrong front", pos="left", gap=0, size="footnotesize", color="#A1381B")
        c.text((x0 + 1.3, 0.3), words, gap=0, size="small")
        c.text((x0 - 0.1, y0 + height + 0.35), r"$R_\mathrm{f}$", gap=0, size="small")
