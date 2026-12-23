"""S13, Chapter 5, fig:fla-steps-get-closer. The way out of the hydrogen atom, 13.6 eV, cut into the ways from step to step."""

from _s13 import page
from _s13_05 import HYDROGEN

from chb.figlib import FULL, figure, tint

INKS = ("#0F6868", "#B7791F", "#2563EB", "#7C3AED", "#DC2626", "#6B7280")


def block(c, a, b, y, h, ink):
    c.path([(a, y), (b, y), (b, y + h), (a, y + h)], closed=True, color=ink, width=0.8, fill=tint(ink, 0.65))


@figure("s13-05-steps-get-closer", size=(FULL, 2.3), kind="drawing",
        alt="A bar of 13.6 electronvolts from step 1 of hydrogen to the place where the electron is free. The piece from step 1 to step 2 takes 10.2 of it, and the piece to step 3 takes 1.89. The last 1.51 electronvolts are drawn again, larger: "
            "0.66 to step 4, 0.31 to step 5, 0.16 to step 6 and 0.38 for all the steps after it.")
def closer(c):
    page(c, FULL, 2.3)
    ends = [*HYDROGEN, 0.0]
    x = lambda e: 0.5 + 11.9 * (e + 13.6) / 13.6
    z = lambda e: 3.6 + 8.8 * (e + 1.51) / 1.51
    for n in range(6):
        a, b = ends[n], ends[n + 1]
        block(c, x(a), x(b), 3.95, 0.8, INKS[n])
        if n < 2:
            c.text(((x(a) + x(b)) / 2, 4.35), f"{b - a:.3g} eV", gap=0, size="small")
        else:
            block(c, z(a), z(b), 1.35, 0.8, INKS[n])
            c.text(((z(a) + z(b)) / 2, 1.75), f"{b - a:.2f}" + (" eV" if n in (2,) else ""), gap=0, size="small")
    for n in (1, 2, 3):
        c.text((x(ends[n - 1]), 5.05), f"step {n}", gap=0, size="small")
    c.text((x(0) + 0.1, 5.05), "out", gap=0, size="small")
    c.segment((x(-1.51), 3.95), (z(-1.51), 2.15), color="muted", width=0.6, dash="dashed")
    c.segment((x(0), 3.95), (z(0), 2.15), color="muted", width=0.6, dash="dashed")
    for n in (3, 4, 5, 6):
        c.text((z(ends[n - 1]), 1.02), f"{n}", gap=0, size="small")
    c.text((z(0), 1.02), "out", gap=0, size="small")
    c.text((3.2, 1.02), "step", gap=0, size="small", pos="left")
    c.text((1.75, 1.75), "the end, larger", gap=0, size="small")
