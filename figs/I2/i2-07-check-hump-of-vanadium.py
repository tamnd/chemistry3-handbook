"""I2, Chapter 7, fig:hmp-check-vanadium. The left half of the row with an empty place for vanadium."""

from _i2_07 import HUE, METAL, ROW, frame, line, page, panel, points, say
from chb.figlib import FULL, figure


@figure("i2-07-check-hump-of-vanadium", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="The left half of the row, from calcium with 0 to manganese with 5 d electrons, with the pencil line. Chromium stands above it. At vanadium there is a question mark on a broken upright line. A note says: first band of vanadium with six "
            "water 12,600 per centimetre.")
def check_hump_of_vanadium(c):
    page(c, FULL, 2.75)
    g = frame(c, (-0.3, 5.3), (2400, 2900), (1.7, 1.2, 9.2, 6.35))
    for k in range(6):
        c.segment(g(-0.3, 2400 + 100 * k), g(5.3, 2400 + 100 * k), color="light", width=0.6)
    g.axes("", "", xticks=(), yticks=(2400, 2500, 2600, 2700, 2800, 2900), over=0.0, grid=False)
    for n in range(6):
        x = g(n, 2400)[0]
        c.segment((x, 1.2), (x, 1.1), width=0.9)
        say(c, x, 0.8, ROW[n], hue="ink" if n in (0, 3, 4, 5) else "muted", bold=n == 3)
        say(c, x, 0.35, str(n), small=True, hue="muted")
    c.path([g(0, line(0)), g(5, line(5))], color=METAL, width=1.4)
    points(c, g, metals=("Ca", "Cr", "Mn"), r=0.13)
    c.segment(g(3, 2400), g(3, 2900), color=HUE["V"], width=1.0, dash="dashed")
    c.circle(g(3, 2760), 0.27, fill="white", color=HUE["V"], width=1.5)
    say(c, *g(3, 2760), "?", bold=True, hue=HUE["V"])
    say(c, 0.1, 6.75, "heat given out, in kJ/mol", pos="right", hue="muted")
    panel(c, 9.6, 2.3, 13.3, 5.6)
    say(c, 11.45, 5.15, "vanadium(II)", bold=True, hue=HUE["V"])
    say(c, 11.45, 4.5, "with six water:")
    say(c, 11.45, 3.75, "first band at")
    c.label((11.45, 3.05), r"12{,}600\ \mathrm{cm^{-1}}", pos="center", gap=0)
