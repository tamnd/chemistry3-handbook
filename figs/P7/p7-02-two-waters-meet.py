"""P7, Chapter 2, fig:sit-two-waters-meet. Thick acid and thin acid touch, and the quick ion runs ahead."""

from _p7 import ANION, CATION, STRUT, WATER, ion, page, tint

from chb.figlib import BACK, FULL, figure

# places of the ions in each panel, in cm from the lower left corner of the panel; the border is at 2.0
PLUS = (((0.35, 0.5), (1.5, 0.95), (0.75, 1.5), (1.45, 2.1), (0.4, 2.55), (1.2, 3.1), (0.5, 3.65), (3.2, 1.2)),
        ((0.35, 0.5), (2.6, 0.95), (0.75, 1.5), (2.7, 2.1), (0.4, 2.55), (2.5, 3.1), (0.5, 3.65), (3.45, 1.5)),
        ((0.35, 0.5), (2.5, 0.95), (0.75, 1.5), (2.6, 2.1), (0.4, 2.55), (2.45, 3.1), (0.5, 3.65), (3.45, 1.5)))
MINUS = (((0.9, 0.5), (1.5, 1.45), (0.3, 1.1), (0.9, 2.1), (1.55, 2.65), (0.65, 3.1), (1.35, 3.65), (3.0, 2.8)),
         ((0.9, 0.5), (1.6, 1.45), (0.3, 1.1), (0.9, 2.1), (1.65, 2.65), (0.65, 3.1), (1.45, 3.65), (3.4, 2.8)),
         ((0.9, 0.5), (2.15, 1.5), (0.3, 1.1), (0.9, 2.1), (2.1, 2.6), (0.65, 3.1), (1.45, 3.65), (3.4, 2.8)))
assert all(len(p) == len(m) for p, m in zip(PLUS, MINUS, strict=True))


@figure("p7-02-two-waters-meet", size=(FULL, 2.45), kind="particles",
        alt="Three panels, each with thick hydrochloric acid at the left and thin acid at the right. First: a sharp border. Second: three "
            "hydrogen ions have crossed the border and the chloride ions are behind. Third: the left side is marked minus and the "
            "right side plus, and a hydrogen ion and a chloride ion go right with arrows of the same length.")
def meet(c):
    page(c, FULL, 2.45)
    y0 = 1.15
    for n, words in enumerate(("the first moment", "the quick one is ahead", "both at one pace")):
        x0 = 0.15 + 4.5 * n
        c.path([(x0, y0), (x0 + 2, y0), (x0 + 2, y0 + 4), (x0, y0 + 4)], closed=True, color=None, fill=tint(WATER, 0.76), layer=BACK)
        c.path([(x0 + 2, y0), (x0 + 4, y0), (x0 + 4, y0 + 4), (x0 + 2, y0 + 4)], closed=True, color=None, fill=tint(WATER, 0.93), layer=BACK)
        c.segment((x0 + 2, y0), (x0 + 2, y0 + 4), color=WATER, width=0.8, dash="solid" if n == 0 else "dashed")
        for x, y in PLUS[n]:
            ion(c, x0 + x, y0 + y, 1, 0.19)
        for x, y in MINUS[n]:
            ion(c, x0 + x, y0 + y, -1, 0.19)
        c.text((x0 + 2, 0.75), STRUT + words)
        if n == 0:
            c.text((x0 + 1, y0 + 4), STRUT + "thick", pos="above", gap=2)
            c.text((x0 + 3, y0 + 4), STRUT + "thin", pos="above", gap=2)
        if n == 1:
            for y in (0.95, 2.1, 3.1):
                c.arrow((x0 + 2.9, y0 + y), (x0 + 3.55, y0 + y), color=CATION, width=1.2)
        if n == 2:
            c.arrow((x0 + 2.8, y0 + 0.95), (x0 + 3.35, y0 + 0.95), color=CATION, width=1.2)
            c.arrow((x0 + 2.4, y0 + 2.6), (x0 + 2.95, y0 + 2.6), color=ANION, width=1.2)
            c.text((x0 + 1, y0 + 4), STRUT + "a little minus", pos="above", gap=2)
            c.text((x0 + 3.05, y0 + 4), STRUT + "a little plus", pos="above", gap=2)
    ion(c, 4.9, 0.25, 1, 0.17)
    c.label((5.12, 0.25), r"\mathrm{H^+}", pos="right", gap=0)
    ion(c, 7.2, 0.25, -1, 0.17)
    c.label((7.42, 0.25), r"\mathrm{Cl^-}", pos="right", gap=0)
