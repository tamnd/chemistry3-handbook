"""M1, Chapter 8, fig:cei-pi-becomes-sigma. What one step of growth costs and what it gives back, in mean bond energies."""

from _m1_08 import FULL, HOT, ONE, RIGHT, W, dot, figure, page, tint, words

CC, DOUBLE = round(83 * 4.184), round(146 * 4.184)
assert (CC, DOUBLE, DOUBLE - CC) == (347, 611, 264)


@figure("m1-08-pi-becomes-sigma", size=(FULL, 2.7), kind="energy-profile",
        alt="A ladder of energy. From the level of the double bond a dashed arrow goes up by 264 to the opened double bond. A second arrow goes down by 347 to the level of the chain, which lies 83 below the start.")
def f(c):
    page(c, FULL, 2.7)
    k, y0 = 0.0125, 2.35
    top, end = y0 + 264 * k, y0 - 83 * k

    def level(x0, x1, y, colour="ink"):
        c.segment((x0, y), (x1, y), color=colour, width=1.8)

    def atoms(x, y, double=True, more=False):
        c.segment((x, y), (x + 0.75, y), color="ink", width=1.4)
        if double:
            c.path([(x + 0.05, y + 0.16), (x + 0.375, y + 0.28), (x + 0.7, y + 0.16)], color=HOT, width=1.8)
        else:
            for a in (0, 0.75):
                c.circle((x + a, y + 0.3), 0.05, fill=HOT, color=HOT, width=0.5)
        if more:
            for a in (-0.65, 0.75):
                c.segment((x + a, y), (x + a + 0.65, y), color=ONE, width=1.8)
        dot(c, (x, y), "full", "#374151", 0.11)
        dot(c, (x + 0.75, y), "full", "#374151", 0.11)
    level(0.5, 3.6, y0)
    atoms(1.65, y0 + 0.35)
    words(c, 2.05, y0 - 0.35, "the monomer")
    level(4.9, 8.0, top)
    atoms(6.1, top + 0.3, False)
    words(c, 6.45, top - 0.35, "the pi bond is open")
    level(9.6, W - 0.3, end)
    c.segment((10.85, end - 0.35), (11.6, end - 0.35), color="ink", width=1.4)
    for a in (10.2, 11.6):
        c.segment((a, end - 0.35), (a + 0.65, end - 0.35), color=ONE, width=2.2)
    dot(c, (10.85, end - 0.35), "full", "#374151", 0.11)
    dot(c, (11.6, end - 0.35), "full", "#374151", 0.11)
    words(c, 11.3, end - 0.75, "a unit of the chain")
    c.arrow((4.25, y0), (4.25, top), color=HOT, width=1.4)
    words(c, 4.05, (y0 + top) / 2, "costs 264", HOT, "left")
    c.arrow((8.8, top), (8.8, end), color=ONE, width=1.4)
    words(c, 9.0, (top + end) / 2 + 0.6, "gives 347", ONE, "right")
    c.segment((3.6, y0), (12.9, y0), color="muted", width=0.7, dash="dashed")
    c.arrow((12.75, y0), (12.75, end), color=RIGHT, width=1.4)
    words(c, 12.6, (y0 + end) / 2, "83 left over", RIGHT, "left")
    words(c, 0.4, 6.4, "kJ for one mole", "mutedtext", "right")
    c.circle((0, 0), 0.001, fill=tint(ONE, 0.9), color=None)
