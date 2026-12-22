"""F4, Chapter 4, fig:cpx-chain. A cobalt with three ammonia and three chlorines, as a chain and as an octahedron."""

from _f4_complex import ball, centre, octahedron, page, plain
from _f4_tags import MARK, MINUS

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-04-chain-or-octahedron", size=(FULL, 2.7), aspect="auto", kind="story",
        alt="Two drawings of a cobalt with three ammonia and three chlorines. Left, the chain: two chlorines sit at the "
            "cobalt, and the third is at the end of a chain of three ammonia, marked loose. It foretells one free chloride. "
            "Right, the octahedron: all six partners sit at the cobalt. It foretells none.")
def chain_or_octahedron(c):
    page(c, FULL, 2.7)
    for x0, x1, words in ((0.15, 7.35, "the chain of Blomstrand and Jørgensen"), (7.65, 13.3, "the drawing of Werner")):
        c.rounded_rect(x0, 0.15, x1, 6.7, 0.12, color="light", width=1.0)
        c.text(((x0 + x1) / 2, 6.3), words, color="muted")
    y, r = 3.6, 0.42
    at = [(2.35 + 1.15 * k, y) for k in range(4)]
    co = (1.1, y)
    for p in ((1.1, y + 1.25), (1.1, y - 1.25)):
        plain(c, co, p, 0.38, r)
        ball(c, p, "Cl", r)
    plain(c, co, at[0], 0.38, r)
    for a, b in zip(at, at[1:], strict=False):
        plain(c, a, b, r, r)
    centre(c, co, "Co", 0.38)
    for p in at[:3]:
        ball(c, p, "NH3", r)
    ball(c, at[3], "Cl", r)
    c.circle(at[3], 0.6, color=MINUS, width=1.4, dash="dashed")
    c.text((at[3][0], y + 0.95), "loose", color=MINUS)
    c.text((3.75, 1.25), "foretells", color="muted")
    c.text((3.75, 0.7), "1 free chloride", color=MARK)
    octahedron(c, 10.5, 3.75, "Co", ["Cl", "NH3", "NH3", "Cl", "NH3", "Cl"], s=1.45, r=0.42, m=0.38)
    c.text((10.5, 1.25), "foretells", color="muted")
    c.text((10.5, 0.7), "no free chloride", color=MARK)
