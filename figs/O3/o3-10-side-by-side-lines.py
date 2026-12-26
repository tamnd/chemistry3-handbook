"""O3, Chapter 10, fig:may-lines. Five partners as lines of lg k against E, from the two numbers of the database."""

from _o3_10 import CATIONS, GREY, NAMES, PARTNERS, dots, levels, lgk, page, plot, spot, tint, words

from chb.figlib import FULL, figure

H = 3.5
FIVE = {"propan-1-amine": (1.1, 0.55), "chloride": (2.05, -0.55), "80 % ethanol": (1.5, -0.55), "methylenecyclopentane": (1.3, -0.5), "styrene": (0.2, -0.75)}


@figure("o3-10-side-by-side-lines", size=(FULL, H), kind="graph",
        alt="Five rising lines of lg k against E of the cation, from -6 to 6. From the highest at the left: propan-1-amine, chloride in 80 % ethanol, 80 % ethanol, "
            "methylenecyclopentane, styrene. The two highest lines are the flattest. Marks show the six cations.")
def five(c):
    page(c, FULL, H)
    f = plot(c, (1.2, 1.25, 9.3, 7.95), (-6, 6), (-6, 12), range(-6, 7, 2), range(-6, 13, 3))
    c.segment(spot(f, -6, 0), spot(f, 6, 0), color=GREY, width=0.7)
    ends = []
    for name in FIVE:
        _, ink, dash = PARTNERS[name]
        f.curve(lambda e, n=name: lgk(n, e), -6, 6, color=ink, width=1.4, dash=dash)
        dots(c, f, [(e, lgk(name, e)) for e in CATIONS], ink, 0.07)
        ends.append((spot(f, 6, lgk(name, 6))[1], name))
    ends.sort()
    for (y, name), z in zip(ends, levels.spread([y for y, _ in ends], 0.5), strict=True):
        _, ink, _ = PARTNERS[name]
        c.path([(9.35, y), (9.65, z)], color=tint(ink, 0.3), width=0.6)
        words(c, 9.72, z, NAMES.get(name, name), ink, "right")
    words(c, 2.4, 1.6, "calm", "mutedtext", "right")
    words(c, 9.2, 1.6, "hot", "mutedtext", "left")
