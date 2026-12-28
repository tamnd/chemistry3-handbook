"""M3, Chapter 14, fig:las-least-work. RT ln(1/x) at 298.15 K against the share of the guest."""

from _m3_14 import FULL, METAL, PULL, figure, mark, math, page, plot, says, words

RT = 8.314462618e-3 * 298.15


@figure("m3-14-least-work-of-unmixing", size=(FULL, 3.0), kind="graph",
        alt="A straight line of least work in kilojoules for a mole against the share of the guest from one in ten to one in ten million. At one in a hundred it is 11.4, at one in ten thousand, indium in our heap, 22.8, at one in a million 34.2.")
def least(c):
    page(c, FULL, 3.0)
    at = plot(c, (1.7, 1.4, 12.3, 6.5), (1, 7), (0, 45), (), (0, 10, 20, 30, 40), "", "least work in kJ/mol", grid=True)
    c.path([at(p, RT * p * math.log(10)) for p in (1, 7)], color=METAL, width=2.2)
    for p in range(1, 8):
        x = at(p, 0)[0]
        c.segment((x, 1.4), (x, 1.32), width=0.8)
        words(c, x, 1.05, f"$10^{{-{p}}}$")
    for p, name in ((2, ""), (4, "indium in our heap: "), (6, "")):
        x, y = at(p, RT * p * math.log(10))
        mark(c, x, y, colour=PULL, r=0.1)
        words(c, x - 0.15, y + 0.33, f"{name}{RT * p * math.log(10):.1f}", pos="left", gap=0, colour=PULL)
    words(c, 7.0, 0.55, "mole fraction of the guest, rarer to the right", colour="mutedtext")
    says(c, 12.3, 1.75, "model: ideal mixture, 25 °C")
