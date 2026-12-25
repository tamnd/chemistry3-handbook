"""O3, Chapter 9, fig:cuh-spectrum-shows-the-common. A model NMR spectrum of two shapes, and a third one that is lost in the noise."""

from _o3_09 import A_INK, B_INK, C_INK, GREY, model, noise, np, page, peaks, pl, say
from _o3_ideas import box

from chb.figlib import FULL, figure

A_AT, B_AT, C_AT = 2.25, 3.05, 2.72


@figure("o3-09-spectrum-shows-the-common", size=(FULL, 2.65), kind="spectrum",
        alt="A model spectrum with one signal for each shape. The signal of A is high and has the area 91. The signal of B is low and has "
            "the area 9. At a marked place between them a third shape has a signal with the area 0.2, which is smaller than the noise.")
def views(c):
    page(c, FULL, 2.65)
    f = pl.Frame(c, (3.5, 1.8), (0, 1.12), box=(0.7, 1.5, 9.4, 6.0))
    c.arrow((9.5, 1.5), (0.5, 1.5), color=GREY, width=0.9)
    for x in (3.4, 3.2, 3.0, 2.8, 2.6, 2.4, 2.2, 2.0):
        p = f(x, 0)
        c.segment(tuple(p), (p[0], p[1] - 0.1), color=GREY, width=0.8)
        say(c, p[0], p[1] - 0.35, f"${x:.1f}$", size="footnotesize")
    say(c, 5.0, 0.65, "chemical shift, ppm")
    xs = np.linspace(3.48, 1.82, 900)
    line = peaks(((A_AT, 91), (B_AT, 9), (C_AT, 0.2)), 0.012)
    top = max(line(x) for x in xs)
    grain = noise(9, len(xs), 0.008)
    third = 0.2 / 91
    assert third < 0.5 * 0.008
    c.path([tuple(f(x, 0.03 + line(x) / top + g)) for x, g in zip(xs, grain, strict=True)], color="ink", width=0.8)
    pa, pb, pc = f(A_AT, 1.0), f(B_AT, 0.13), f(C_AT, 0.06)
    say(c, pa[0] + 0.3, pa[1] - 0.3, "A, area 91", pos="right", color=A_INK)
    say(c, pb[0], pb[1] + 0.35, "B, area 9", color=B_INK)
    c.arrow((pc[0], pc[1] + 1.35), (pc[0], pc[1] + 0.1), color=C_INK, width=1.1)
    say(c, pc[0], pc[1] + 1.65, "C, area 0.2", color=C_INK)
    say(c, 10.0, 4.6, "What you see: A, B", pos="right")
    say(c, 10.0, 4.1, "What is there: A, B, C", pos="right")
    say(c, 10.0, 3.6, "Who reacts?", pos="right", color="accent")
    say(c, 10.0, 3.1, "It does not say.", pos="right", color="accent")
    model(c, 13.3, 0.25)
