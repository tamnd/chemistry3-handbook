"""O3, Chapter 1: rate law as a list of atoms."""

from _o3_01 import GREY, IN, OUT, math, np, page, tint, way, words

from chb.figlib import FULL, figure


@figure("o3-01-rate-law-as-a-list-of-atoms", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="From left to right. The rate law r equals k times A times B, with the order 1 at both. A list of members: one A and "
            "one B. An energy hill with a dashed ring on its top that holds one A and one B, with a question mark for how they "
            "stand.")
def rate_law_as_a_list_of_atoms(c):
    page(c, FULL, 2.1)
    words(c, 2.05, 3.9, "$r = k\\,[\\mathrm{A}]^{1}[\\mathrm{B}]^{1}$")
    words(c, 2.05, 5.0, "the law", "mutedtext")
    way(c, 3.75, 2.9, 0.9)
    words(c, 6.1, 5.0, "the members", "mutedtext")
    for y, t, ink in ((3.75, "A", IN), (2.5, "B", OUT)):
        words(c, 5.35, y, "one", pos="right")
        c.circle((6.75, y), 0.33, fill=tint(ink, 0.8), color=ink, width=1.1)
        words(c, 6.75, y, t, ink)
    way(c, 7.6, 2.9, 0.9)
    x = np.linspace(8.7, 13.4, 90)
    c.path([(u, 0.45 + 2.3 * math.exp(-((u - 11.05) / 0.85) ** 2)) for u in x], color="ink", width=1.3)
    words(c, 11.05, 5.0, "on the pass", "mutedtext")
    c.circle((11.05, 3.75), 0.95, color=GREY, width=1.0, dash="dashed", fill="white")
    for u, t, ink in ((10.68, "A", IN), (11.42, "B", OUT)):
        c.circle((u, 3.85), 0.33, fill=tint(ink, 0.8), color=ink, width=1.1)
        words(c, u, 3.85, t, ink)
    words(c, 11.05, 3.18, "?")
    words(c, 2.05, 2.3, "its k is one number", "mutedtext")
