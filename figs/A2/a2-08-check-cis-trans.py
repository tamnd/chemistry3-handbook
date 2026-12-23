"""A2, Chapter 8, fig:cpl-check-cis-trans. Two pairs of doublets with their places in hertz, for the check."""

from _a2_08 import FULL, PROTON, STRUT, drawn, figure, page, solved, tag

HZ = 0.13
PAIRS = (("P", 3099.0, 2890.0, 12.0), ("Q", 3740.5, 3173.5, 15.8))


@figure("a2-08-check-cis-trans", size=(FULL, 3.0), aspect="auto", kind="spectrum",
        alt="Two rows with two doublets each. P has lines at 3105.0 and 3093.0 Hz and at 2896.0 and 2884.0 Hz. Q has lines at 3748.4 and 3732.6 Hz and at 3181.4 and 3165.6 Hz.")
def pairs(c):
    page(c, FULL, 3.0)
    for k, (letter, a, b, j) in enumerate(PAIRS):
        y0 = 4.4 - 3.7 * k
        tag(c, 0.5, y0 + 1.3, letter, r=0.3)
        lines = solved((a, b), {(0, 1): j})
        for m, x in ((a, 4.0), (b, 10.1)):
            c.segment((x - 2.6, y0), (x + 2.6, y0), color="ink", width=0.7)
            drawn(c, lambda f, m=m, x=x: x - (f - m) * HZ, y0, 1.9, lines, m - 20, m + 20, 1.2, 0.6)
            for side in (1, -1):
                at = m + side * j / 2
                c.text((x - side * j / 2 * HZ, y0 + 2.2), STRUT + f"{at:.1f}", size="small", pos="left" if side == 1 else "right", gap=-6)
    c.text((7.0, 0.2), STRUT + "places in hertz", color=PROTON)
