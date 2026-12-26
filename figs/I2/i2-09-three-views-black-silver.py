"""I2, Chapter 9, fig:hsb-three-views. The dark spoon as one sees it, as layers of particles, and as symbols."""

from _i2_09 import METAL, STRUT, SULFUR, page, spoon, tint

from chb.figlib import FULL, figure, style

COLOURS = "real"


@figure("i2-09-three-views-black-silver", size=(FULL, 2.4), aspect="auto", kind="three-views",
        alt="Three frames. What you see: a silver spoon with a black bowl. What the particles do: rows of grey silver atoms, and on them a thin layer of silver ions and "
            "yellow sulfide ions. What the symbols say: two silver chloride and one hydrogen sulfide ion give silver sulfide, two chloride ions and one hydrogen ion, with "
            "a constant of about ten to the power 16.7.")
def views(c):
    page(c, FULL, 2.4)
    y0, y1 = 0.7, 5.35
    for a, b, head, foot in ((0.1, 3.5, "(a) What you see", "a dark layer"), (3.7, 7.9, "(b) What is there", "drawn as a model"),
                             (8.1, 13.36, "(c) What the symbols say", "a trace of sulfur is enough")):
        c.path([(a, y0), (b, y0), (b, y1), (a, y1)], color="light", width=style.AXIS, closed=True, layer=0)
        c.text(((a + b) / 2, 5.7), STRUT + head, gap=0)
        c.text(((a + b) / 2, 0.35), STRUT + foot, gap=0, color="mutedtext")
    spoon(c, 1.8, 1.95, 0.98)
    silver = sulfide = 0
    for row in range(3):
        for k in range(9 - row % 2):
            c.circle((4.05 + 0.44 * k + 0.22 * (row % 2), 1.05 + 0.38 * row), 0.21, n=32, fill="#CBD5E1", color=METAL, width=0.7)
    for row in range(3):
        for k in range(8):
            p = (4.05 + 0.44 * k + 0.22 * ((row + 1) % 2), 2.35 + 0.42 * row)
            s = (k + row) % 3 == 1
            silver, sulfide = silver + (not s), sulfide + s
            c.circle(p, 0.21 if s else 0.16, n=32, fill=tint(SULFUR, 0.35) if s else "#94A3B8", color=SULFUR if s else "#334155", width=0.9)
            if not s:
                c.segment((p[0] - 0.07, p[1]), (p[0] + 0.07, p[1]), color="#1E293B", width=0.8)
                c.segment((p[0], p[1] - 0.07), (p[0], p[1] + 0.07), color="#1E293B", width=0.8)
            else:
                c.segment((p[0] - 0.08, p[1]), (p[0] + 0.08, p[1]), color="#1E293B", width=0.8)
    assert silver == 2 * sulfide
    c.label((4.0, 4.55), r"\mathrm{Ag^+}\ \text{and}\ \mathrm{S^{2-}}", pos="right", gap=0)
    c.path([(5.7, 4.3), (5.7, 3.5)], width=0.8, arrow="->")
    for y, s in ((4.45, r"\mathrm{2\,AgCl + HS^-}"), (3.55, r"\rightleftharpoons\ \mathrm{Ag_2S + 2\,Cl^- + H^+}"), (2.2, r"K \approx 10^{16.7}")):
        c.label((8.5, y), s, pos="right", gap=0)
