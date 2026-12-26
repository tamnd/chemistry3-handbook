"""M1, Chapter 12, fig:rop-metathesis. A metal with a double bond to carbon opens a ring by way of a square."""

from _m1_12 import FILL, FULL, GREY, ONE, TWO, draw, figure, lines, page, tag, tint

EIGHT = {2: (0, 1), 3: (0, 0), 4: (0.707, -0.707), 5: (1.707, -0.707), 6: (2.414, 0), 7: (2.414, 1), 8: (1.707, 1.707), 9: (0.707, 1.707)}
REST = "[CH2:4][CH2:5][CH2:6][CH2:7][CH2:8][CH2:9]"
STATES = (("[CH3:10][CH:1]=[CH2:11].[CH:3]1" + REST + "[CH:2]=1", 1.45),
          ("[CH3:10][CH:1]1[CH2:11][CH:3]2" + REST + "[CH:2]12", 1.0),
          ("[CH3:10][CH:1]=[CH:2][CH2:9][CH2:8][CH2:7][CH2:6][CH2:5][CH2:4][CH:3]=[CH2:11]", 1.0))


@figure("m1-12-metathesis-in-a-ring", size=(FULL, 1.85), kind="mechanism",
        alt="Three pictures. First, a metal M with a double bond to the carbon atom at the end of the chain P, beside the double bond of a ring of eight. Second, M and three carbon atoms form a square. Third, the double bonds are now between the end of the chain and the ring, and between M and the other carbon atom of the ring, which is open.")
def f(c):
    page(c, FULL, 1.85)
    b, y = 0.66, 1.95
    for (smiles, off), x in zip(STATES, (0.85, 5.45, 10.0), strict=True):
        xy = {k: (p[0] + off, p[1]) for k, p in EIGHT.items()} | {11: (0, 0), 1: (0, 1), 10: (-0.7, 1.7)}
        c.polygon([(x + b * u, y + b * v) for u, v in ((-0.12, -0.12), (off + 0.12, -0.12), (off + 0.12, 1.12), (-0.12, 1.12))], fill=tint(GREY, 0.88), color=None, layer=FILL)
        draw(c, smiles, xy, x, y + b, bond=b)
        tag(c, (x, y), r"\textbf{M}", TWO, 0.22)
        tag(c, (x - 0.75 * b, y + 1.75 * b), "P", ONE)
    c.arrow((3.75, 2.3), (4.55, 2.3), color="ink", width=1.3)
    c.arrow((8.15, 2.3), (8.95, 2.3), color="ink", width=1.3)
    for x, t in ((1.9, ["two double bonds meet"]), (6.5, ["a square for a moment"]), (11.2, ["the ring is open"])):
        lines(c, x, 0.4, t, GREY)
