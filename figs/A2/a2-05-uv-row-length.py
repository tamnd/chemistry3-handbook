"""A2, Chapter 5, fig:ifr-uv-row-length. The energy of the packet against 1/N for rows of double bonds. The line is a fit through the four chains with methyl ends."""

from _a2_05 import FULL, WIDTH, np, page, ph, text

from chb.figlib import figure

H = 3.1
E = lambda nm: 119627 / nm
METHYL = ((4, 309.7), (5, 341.7), (6, 370.7), (7, 396.9))
OTHERS = ((2, 217, "buta-1,3-diene"), (3, 258, "hexa-1,3,5-triene"), (4, 290, ""), (11, 451, "$\\beta$-carotene"))
SLOPE, FOOT = np.polyfit([1 / n for n, _ in METHYL], [E(w) for _, w in METHYL], 1)
assert (round(SLOPE, 1), round(FOOT, 1)) == (788.7, 190.4)


@figure("a2-05-uv-row-length", size=(FULL, H), kind="graph",
        alt="Points of the energy against one divided by the number of double bonds. Four filled points, for 4 to 7 double bonds, lie on a line that rises to the right. Open points for other molecules, from beta-carotene with 11 double bonds to butadiene with 2, lie near the line.")
def rows(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 0.55), (200, 600), box=(1.4, 1.3, WIDTH - 0.4, 7.0))
    f.axes("", "", xticks=(), yticks=(200, 300, 400, 500, 600))
    text(c, 0.1, 7.5, "energy in kJ/mol", pos="right", gap=0, size="small")
    text(c, (1.0 + WIDTH) / 2, 0.35, "number of double bonds in the row, each at the place $1/N$", size="small")
    for n in (2, 3, 4, 5, 6, 7, 11):
        c.tick(tuple(f(1 / n, 200)), (0, 1), length=5)
        text(c, *f(1 / n, 200), str(n), pos="below", gap=4)
    line = lambda a, b: [f(t, FOOT + SLOPE * t) for t in (a, b)]
    c.path(line(1 / 7, 1 / 4), width=1.4)
    for a, b in ((0.03, 1 / 7), (1 / 4, 0.505)):
        c.path(line(a, b), width=0.9, dash="dashed")
    for n, w in METHYL:
        c.circle(tuple(f(1 / n, E(w))), 0.1, n=30, color="ink", fill="ink")
    for n, w, words in OTHERS:
        p = f(1 / n, E(w))
        c.circle(tuple(p), 0.1, n=30, color="ink", fill="white", width=1.2)
        if words:
            text(c, p[0] + 0.25, p[1] - 0.3 if n != 3 else p[1] + 0.35, words, pos="right" if n != 3 else "left", gap=0)
    p = f(1 / 5, E(341.7))
    text(c, p[0] + 0.9, p[1] - 0.75, "chains with a methyl group at each end", pos="right", gap=0)
    c.segment((p[0] + 0.85, p[1] - 0.7), (p[0] + 0.12, p[1] - 0.12), width=0.6)
