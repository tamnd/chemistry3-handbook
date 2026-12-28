"""Q2, Chapter 9, fig:spr-by-terms. The energy of butane at four angles as piled bars."""

from _q2_09 import FIELD, FILL, FULL, GRADIENT, GREY, HYBRID, PARTS, SMALL, TURN, graph, page, rect, words

from chb.figlib import figure


@figure("q2-09-energy-by-terms", size=(FULL, 2.9), kind="graph",
        alt="Piled bars for butane at the twists 0, 60, 120 and 180 degrees, by MMFF94, in kilojoules per mole. At 0 the bar is 21.8 "
            "high: bends 9.8, twist 6.9, far pairs 4.2 and small parts for the stretch. At 60 it is 3.5, almost all from bends. At 120 it "
            "is 16.6, with 12.0 from the twist. At 180 degrees all is zero, because this shape is the start of the count.")
def fig(c):
    page(c, FULL, 2.9)
    f = graph(c, (1.2, 1.35, 9.4, 6.5), (0, 4), (-1, 23), (), (0, 5, 10, 15, 20), "angle of twist / degree", "energy above the anti shape / (kJ/mol)", xat=-1)
    c.segment(f(0, 0), f(4, 0), color=GREY, width=0.7)
    looks = {"bend": (HYBRID, 0.55, "bends"), "twist": (FIELD, 0.45, "twist"), "push_and_pull": (GRADIENT, 0.6, "far pairs"), "small": (GREY, 0.7, "stretch and coupling")}
    sums = []
    for j, angle in enumerate((0, 60, 120, 180)):
        i = TURN.index(angle)
        parts = {"bend": PARTS["bend"][i], "twist": PARTS["twist"][i], "push_and_pull": PARTS["push_and_pull"][i], "small": PARTS["stretch"][i] + PARTS["stretch_bend"][i]}
        up = down = 0.0
        for k, v in parts.items():
            a = up if v >= 0 else down
            (x0, y0), (x1, y1) = f(j + 0.2, a), f(j + 0.8, a + v)
            if abs(v) > 0.05:
                rect(c, x0, y0, x1, y1, color=looks[k][0], fill=looks[k][0], k=looks[k][1], width=0.8, layer=FILL)
            if v > 2.5:
                words(c, (x0 + x1) / 2, (y0 + y1) / 2, f"{v:.1f}", size=SMALL)
            up, down = (up + v, down) if v >= 0 else (up, down + v)
        sums.append(round(sum(parts.values()), 1))
        words(c, f(j + 0.5, 0)[0], f(0, max(up, 0))[1] + 0.27, f"{sum(parts.values()):.1f}")
        words(c, f(j + 0.5, 0)[0], 1.05, str(angle), size=SMALL)
    assert sums == [21.8, 3.5, 16.6, 0.0]
    for i, (hue, k, name) in enumerate(list(looks.values())[::-1]):
        y = 5.5 - 0.7 * i
        rect(c, 9.8, y - 0.17, 10.2, y + 0.17, color=hue, fill=hue, k=k)
        words(c, 10.35, y, name, pos="right")
