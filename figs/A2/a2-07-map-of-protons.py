"""A2, Chapter 7, fig:shi-map. The lands of the groups on the axis of the proton shifts, from the table of the section."""

from _a2_07 import ALIEN, AXIS, CLOUD, FULL, GREY, PROTON, STRUT, WIDE, Sheet, figure, page, tint

LANDS = ((0.8, 1.6, "chain", PROTON), (1.6, 2.9, "beside C=C, C=O or a ring", PROTON), (2.7, 4.1, "beside Br or Cl", PROTON),
         (3.3, 5.0, "beside O", PROTON), (4.8, 7.7, "on a C=C", CLOUD), (6.4, 8.1, "on a ring of benzene", ALIEN),
         (9.5, 10.0, "aldehyde", CLOUD))


@figure("a2-07-map-of-protons", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="An axis of proton shifts from 12 to 0 ppm. Bars above it show the lands of the groups: chain 0.8 to 1.6, beside a double bond or "
            "a ring 1.6 to 2.9, beside bromine or chlorine 2.7 to 4.1, beside oxygen 3.3 to 5.0, on a double bond 4.8 to 7.7, on a "
            "ring of benzene 6.4 to 8.1, aldehyde 9.5 to 10. A pale dashed bar over the whole axis is OH and NH.")
def lands(c):
    page(c, FULL, 3.4)
    s = Sheet(c, (0.4, WIDE - 0.4, 1.1, 8.0), 12, 0, "proton", range(0, 13, 2), AXIS, mark=False)
    for t in range(0, 13, 2):
        c.segment((s.x(t), 1.1), (s.x(t), 7.0), color=tint(GREY, 0.75), width=0.5)
    for k, (lo, hi, words, ink) in enumerate(LANDS):
        y = 1.55 + 0.78 * k
        c.rounded_rect(s.x(hi), y - 0.22, s.x(lo), y + 0.22, 0.1, color=ink, width=0.9, fill=tint(ink, 0.6))
        if k < 4:
            c.text((s.x(hi) - 0.15, y), STRUT + words, pos="left", gap=0)
        else:
            c.text((s.x(lo) + 0.15, y), STRUT + words, pos="right", gap=0)
    y = 1.55 + 0.78 * 7
    c.rounded_rect(s.x(11.8), y - 0.22, s.x(0.5), y + 0.22, 0.1, color=GREY, width=0.8, dash="dashed")
    c.text((s.x(6), y), STRUT + "OH and NH: almost anywhere", color="mutedtext")
    c.arrow((s.x(1.5), 8.1), (s.x(10.5), 8.1), color="ink", width=1.4)
    c.rounded_rect(s.x(8.6), 7.8, s.x(3.4), 8.4, 0.05, color=None, fill="white")
    c.text((s.x(6), 8.1), STRUT + "a neighbour pulls electrons away")
