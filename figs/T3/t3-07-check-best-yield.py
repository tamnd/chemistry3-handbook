"""T3, Chapter 7, fig:cgr-check-best-yield. Check question: three products from one glucose. Which one keeps most of the mass?"""

from _t3 import STRUT, page, words
from _t3_07 import OXYGEN, atom, math, molar

from chb.figlib import FULL, figure


@figure("t3-07-check-best-yield", size=(FULL, 2.9), kind="structure",
        alt="Three molecules. HMF, C6H6O3, a ring of four carbon atoms and one oxygen with two arms, 126.1 g for one mole, one "
            "molecule from one glucose. Ethanol, C2H6O, 46.07 g for one mole, two molecules. Isobutene, C4H8, 56.11 g for one mole, "
            "one molecule.")
def views(c):
    page(c, FULL, 2.9)
    assert [round(molar(f), 2) for f in ("C6H6O3", "C2H6O", "C4H8")] == [126.11, 46.07, 56.11]
    for x, n, f, m, k in ((2.4, "HMF", "C₆H₆O₃", "126.1", "1 molecule"), (6.75, "ethanol", "C₂H₆O", "46.07", "2 molecules"), (11.1, "isobutene", "C₄H₈", "56.11", "1 molecule")):
        words(c, x, 6.9, n)
        words(c, x, 2.5, [f"{f}, {m} g/mol", f"{k} from", "one glucose"])
    R = 0.75
    ring = [(2.4 + R * math.cos(math.radians(a)), 4.6 + R * math.sin(math.radians(a))) for a in (90, 162, 234, 306, 18)]
    c.path(ring, closed=True, color="ink", width=1.6)
    for a, b in ((1, 2), (3, 4)):
        p, q = ring[a], ring[b]
        m = lambda t: (t[0] + 0.16 * (2.4 - t[0]), t[1] + 0.16 * (4.6 - t[1]))                      # noqa: E731
        c.segment(m(p), m(q), color="ink", width=1.4)
    atom(c, *ring[0], "O", OXYGEN)
    l1 = (ring[1][0] - 0.6, ring[1][1] + 0.4)
    c.path([ring[1], l1, (l1[0], l1[1] + 0.7)], color="ink", width=1.6)
    c.text((l1[0], l1[1] + 0.68), STRUT + "HO", pos="above", size="small", color=OXYGEN, gap=1)
    r1 = (ring[4][0] + 0.6, ring[4][1] + 0.4)
    c.segment(ring[4], r1, color="ink", width=1.6)
    for a in (-0.05, 0.05):
        c.segment((r1[0] + a, r1[1]), (r1[0] + a, r1[1] + 0.7), color="ink", width=1.4)
    c.text((r1[0], r1[1] + 0.68), STRUT + "O", pos="above", size="small", color=OXYGEN, gap=1)
    c.path([(5.85, 4.5), (6.6, 4.95), (7.35, 4.5)], color="ink", width=1.6)
    c.text((7.35, 4.5), STRUT + "OH", pos="right", size="small", color=OXYGEN, gap=2)
    c.path([(10.35, 4.3), (11.1, 4.7), (11.85, 4.3)], color="ink", width=1.6)
    for a in (-0.05, 0.05):
        c.segment((11.1 + a, 4.7), (11.1 + a, 5.5), color="ink", width=1.4)
    words(c, 13.2, 0.45, "glucose: 180.2 g/mol", pos="left", colour="mutedtext")
