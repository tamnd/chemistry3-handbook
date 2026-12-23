"""I2, Chapter 1, fig:wer-valley. The conductivity of the platinum salts against the number of ammonia, from the data set."""

from _i2_01 import page, readings, value

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
WALDEN = 256.8                      # K2[PtCl6] in 1024 litres, from Walden, on page 55 of the paper
HUE = "#1D4ED8"


@figure("i2-01-valley-of-platinum", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Two graphs of the molar conductivity against the number of ammonia, which falls from left to right. Left, platinum with four hands: "
            "six ammonia 522.9, four 228.9, two 3.52, one 108.5, none 256.8; for five and three open rings on the lower axis, no value. "
            "Right, platinum with two hands: four ammonia 260.8, two 1.17, one 106.8, none 267.6; for three an open ring. Both "
            "have the form of a valley with the bottom at two ammonia.")
def valley_of_platinum(c):
    page(c, FULL, 3.1)
    start = readings()[1]
    left = {6: value("Chlorid der Base von Drechsel"), 4: value("Platinidiamminchlorid"), 2: start["Platiniamminchlorid"][0][1],
            1: start["Zweites Salz von Cossa"][0][1], 0: WALDEN}
    right = {4: value("Platodiamminchlorid"), 2: start["Platosemidiamminchlorid"][0][1], 1: value("Erstes Salz von Cossa"),
             0: value("Kaliumplatochlorid")}
    for data, top, x0, x1, title, open_ones in ((left, 6, 1.0, 7.7, "platinum with four hands", (5, 3)),
                                                (right, 4, 8.9, 13.1, "platinum with two hands", (3,))):
        g = ph.Frame(c, (0, top), (0, 600), box=(x0, 1.2, x1, 6.9))
        g.axes("", "", "", "", xticks=range(top + 1), xticklabels=[str(top - k) for k in range(top + 1)], yticks=range(0, 601, 100), over=0.12)
        shown = sorted(data, reverse=True)
        assert min(data, key=data.get) == 2
        c.path([g(top - n, data[n]) for n in shown], color=HUE, width=1.0, dash="dashed")
        for n in shown:
            c.circle(g(top - n, data[n]), 0.1, fill=HUE, color=HUE, width=0.5)
            words = f"{data[n]:g}"
            dx, dy, side = {6: (0.2, 0.05, "right"), 4: (0.2, 0.2, "right"), 2: (0.0, 0.38, "center"), 1: (-0.2, 0.15, "left"),
                            0: (-0.22, 0.22, "left")}[n]
            p = g(top - n, data[n])
            c.text((p[0] + dx, p[1] + dy), words, pos=side, gap=0, color=HUE)
        for n in open_ones:
            c.circle(g(top - n, 0), 0.12, fill="white", color="#475569", width=1.2)
            c.text((g(top - n, 0)[0], 1.62), "no value", gap=0, color="muted")
        c.text(((x0 + x1) / 2, 7.5), title, gap=0)
        c.text(((x0 + x1) / 2, 0.35), "number of ammonia", gap=0)
    c.text((0.1, 7.5), r"$\mu$", pos="right", gap=0)
