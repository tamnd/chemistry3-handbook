"""Q2, Chapter 2, fig:lev-rounds. The distance to the end after each round, with steps of ten. Data: data/Q2/water-ladder, rounds.csv, and the start from examples/Q2/water."""
from _q2_02 import FULL, HF, INK, KJ, STRUT, WAVE, computed, figure, frame, lines, math, page, table, tens

START = -73.285796          # round 0, printed by examples/Q2/cmd/02-water


@figure("q2-02-rounds-of-water", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph with the number of the round from 0 to 12 to the right and the distance of the energy from its end upwards, on a scale with steps of ten from 0.00001 to 10 000 kJ/mol. "
            "The points fall steeply from 4349 at the start to 1.6 in round 3, and from round 4 on along a straight line. A dashed line marks 1 kJ/mol.")
def rounds(c):
    page(c, FULL, 3.0)
    r = table("water-ladder", "rounds")
    key = next(k for k in r[0] if k.startswith("energy"))
    e = [START] + [float(x[key]) for x in r]
    rest = [(x - e[-1]) * KJ for x in e]
    assert abs(rest[0] - 4348.57) < 0.02 and abs(rest[1] - 299.19) < 0.01 and abs(rest[5] - 0.0627) < 0.0002
    f = frame(c, (0, 12.4), (-5.2, 4), (1.9, 1.15, 12.6, 6.75))
    f.axes("", "", grid=True, xticks=list(range(0, 13, 2)), yticks=list(range(-5, 5)), yticklabels=[""] * 10)
    tens(c, "y", -5, 4, lambda k: f(0, k)[1], f(0, 0)[0], labels={4: "10 000", 3: "1000", 2: "100", 1: "10", 0: "1", -1: "0.1", -2: "0.01", -3: "0.001", -4: "0.0001", -5: "0.00001"})
    c.text((0.1, 7.3), STRUT + "distance from the end, kJ/mol", pos="right", gap=0)
    c.text((7.25, 0.3), STRUT + "round")
    c.segment(f(0, 0), f(12.4, 0), color="muted", width=1.0, dash="dashed")
    slope = (math.log10(rest[11]) - math.log10(rest[4])) / 7
    c.segment(f(3, math.log10(rest[4]) - slope), f(11, math.log10(rest[4]) + 7 * slope), color=WAVE, width=1.0)
    for i, v in enumerate(rest[:12]):
        computed(c, f(i, math.log10(v)), HF if i < 4 else INK, r=2.6)
    for x0, y0, x1, y1 in ((2.85, 5.85, 6.6, 6.55), (7.9, 4.42, 12.35, 5.45)):
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=None, fill="white")
    lines(c, 3.0, 6.2, "a start without any push", pos="right", color=HF)
    lines(c, 8.0, 5.15, "from here on each round", "takes the same share of the rest", pos="right", color=WAVE)
