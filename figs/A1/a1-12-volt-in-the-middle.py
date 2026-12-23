"""A1, Chapter 12, fig:elc-stations. The way of a reading in four stations, with the numbers of the lemonade."""

from _a1_12 import GREY, RIGHT, STRUT, beaker, bottle, box, ion, meter, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ZERO, SLOPE, READ = 6.72, 56.14, 242
PH = ZERO - READ / SLOPE
assert f"{PH:.2f}" == "2.41" and f"{10 ** -PH:.4f}" == "0.0039"


@figure("a1-12-volt-in-the-middle", size=(FULL, 2.65), aspect="auto", kind="map",
        alt="Four boxes with arrows. An ion in the sample with the activity 0.0039. A voltage of 242 millivolts. A falling line that turns 242 millivolts into 2.41. A window with pH 2.41. Two bottles "
            "of buffer point to the line from below.")
def stations(c):
    page(c, FULL, 2.65)
    w, gap = 2.82, 0.7
    xs = [0.05 + k * (w + gap) for k in range(4)]
    for x, head, foot in zip(xs, ("1 an ion", "2 a voltage", "3 a line", "4 a number"), ("in the sample", "from the electrode", "from the buffers", "in the window"), strict=True):
        box(c, x, 2.35, x + w, 5.35, RIGHT if head[0] == "3" else "ink", 0.92)
        c.text((x + w / 2, 5.75), STRUT + head)
        c.text((x + w / 2, 1.98), STRUT + foot, color="mutedtext")
    for x in xs[1:]:
        c.arrow((x - gap + 0.08, 3.85), (x - 0.08, 3.85), color="ink", width=1.4)
    m = xs[0] + w / 2
    beaker(c, m, 3.35, 1.9, 1.75, 0.72, "#D9B300")
    for dx, dy in ((-0.55, 0.45), (0.1, 0.85), (0.6, 0.35)):
        ion(c, m + dx, 3.35 + dy, 1, 0.19)
    c.text((m, 2.8), r"$a = 0.0039$")
    c.text((xs[1] + w / 2, 3.85), rf"${READ}\ \mathrm{{mV}}$", size="large")
    f = ph.Frame(c, (0, 9), (0, 300), box=(xs[2] + 0.45, 2.75, xs[2] + w - 0.3, 5.0))
    c.path([f(0, 300), f(0, 0), f(9, 0)], color="ink", width=1.0)
    c.path([f(ZERO - 300 / SLOPE, 300), f(ZERO, 0)], color=RIGHT, width=1.8)
    c.path([f(0, READ), f(PH, READ), f(PH, 0)], color="ink", width=1.0, dash="dashed")
    c.text(f(6.3, 210), "pH 2.41", size="footnotesize")
    meter(c, xs[3] + w / 2, 3.85, "pH 2.41", 2.3, 0.95)
    x = xs[2] + w / 2
    bottle(c, x - 0.62, 0.1, "4.01", h=1.15)
    bottle(c, x + 0.62, 0.1, "6.86", h=1.15)
    c.arrow((x, 1.2), (x, 1.72), color=GREY, width=1.2)
    c.text((x - 1.4, 0.55), STRUT + "a person with two buffers", pos="left", gap=0, color="mutedtext")
