"""A2, Chapter 8, fig:cpl-same-step. Two pairs of partners with their steps, and one line without a partner."""

from _a2_08 import BIG, FULL, GREY, PROTON, SMALL, STRUT, bars, figure, page, row, span

HZ = 0.13                                          # centimetres for one hertz
COMBS = ((1.75, 3, 7.1, BIG), (4.7, 2, 6.2, SMALL), (7.1, 0, 0, GREY), (9.3, 2, 6.2, SMALL), (12.1, 2, 7.1, BIG))


@figure("a2-08-same-step-two-sides", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Five signals on one line: a quartet, a triplet, a single line, a triplet and a triplet. A wide arc joins the first one with the last one, and both "
            "have the step 7.1 Hz. A smaller arc joins the second one with the fourth, and both have the step 6.2 Hz. The single line has no arc.")
def same(c):
    page(c, FULL, 2.7)
    c.segment((0.2, 1.4), (13.2, 1.4), color="ink", width=0.7)
    for x, n, j, ink in COMBS:
        x0 = x - n * j * HZ / 2
        bars(c, x0, j * HZ, 1.4, row(n), 2.0, PROTON, 2.6)
        if n:
            span(c, x0 + (n - 1) * j * HZ, x0 + n * j * HZ, 1.12, f"{j} Hz", ink, up=False, gap=1)
        else:
            c.text((x, 0.75), STRUT + "no step", color=GREY)
    for a, b, top, ink in ((1.75, 12.1, 5.9, BIG), (4.7, 9.3, 4.9, SMALL)):
        d = (b - a) / 6
        c.path([(a, 3.6), (a + 0.35 * d, top - 0.75), (a + d, top - 0.2), (a + 2 * d, top), (b - 2 * d, top), (b - d, top - 0.2), (b - 0.35 * d, top - 0.75), (b, 3.6)],
               color=ink, width=1.4, smooth=True)
        c.text(((a + b) / 2, top), STRUT + "the same step", color=ink, pos="above", gap=2)
