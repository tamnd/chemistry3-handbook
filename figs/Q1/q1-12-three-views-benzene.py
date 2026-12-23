"""Q1, Chapter 12, fig:huc-three-views. A bottle, a flat ring with its cloud, and the table of its neighbours."""

from _q1_12 import BACK, FILL, FULL, MAIN, MINUS, PLUS, corners, flat, math, matrix, np, page, ring, sticks, table, tint

from chb.figlib import figure


def halo(c, at, s, colour, layer, inner=0.55, outer=1.42):
    """A pale ring seen from the side: the cloud on one side of the plane."""
    t = np.linspace(0, 2 * math.pi, 72)
    big = [flat((outer * math.cos(a), outer * math.sin(a)), at, s) for a in t]
    small = [flat((inner * math.cos(a), inner * math.sin(a)), at, s) for a in t]
    c.path(big + small[::-1], color=None, fill=tint(colour, 0.6), closed=True, opacity=0.75, layer=layer)
    c.path(big, color=colour, width=0.8, layer=layer)
    c.path(small, color=colour, width=0.8, layer=layer)


@figure("q1-12-three-views-benzene", size=(FULL, 2.4), aspect="auto", kind="three-views",
        alt="Three pictures side by side. Left, a closed bottle with a clear liquid and the label benzene. Middle, a flat ring of six atoms seen from the side, "
            "with a blue cloud above the plane and an orange one below. Right, a table with six rows and six columns of zeros and ones; each row has two ones.")
def views(c):
    page(c, FULL, 2.4)
    for x, words in ((1.95, "what you see"), (6.4, "what the particles do"), (11.1, "what the symbols say")):
        c.text((x, 5.75), words, color="muted")
    for x in (3.95, 8.85):
        c.segment((x, 0.3), (x, 5.95), color="light", width=0.6)
    # the bottle
    c.polygon([(0.95, 0.7), (2.95, 0.7), (2.95, 3.1), (0.95, 3.1)], color=None, fill=tint("#0EA5E9", 0.88), layer=BACK)
    c.segment((0.95, 3.1), (2.95, 3.1), color="#94A3B8", width=1.0)
    c.path([(0.95, 0.7), (2.95, 0.7), (2.95, 3.5), (2.35, 4.1), (2.35, 4.55), (1.55, 4.55), (1.55, 4.1), (0.95, 3.5)], width=1.5, closed=True)
    c.polygon([(1.45, 4.55), (2.45, 4.55), (2.45, 5.1), (1.45, 5.1)], width=1.2, fill="#4B5563")
    c.polygon([(1.1, 1.3), (2.8, 1.3), (2.8, 2.4), (1.1, 2.4)], width=0.8, fill="white")
    c.text((1.95, 1.85), "benzene")
    # the ring and its cloud
    at, s = (6.4, 2.95), 1.25
    p = [flat(q, at, s) for q in corners(6)]
    halo(c, (at[0], at[1] - 0.62), s, MINUS, BACK)
    sticks(c, p, ring(6), width=2.0, layer=FILL)
    for q in p:
        c.circle(q, 0.13, color=None, fill="#4B5563", layer=FILL)
    halo(c, (at[0], at[1] + 0.62), s, PLUS, MAIN)
    c.label((8.35, 3.95), "+", pos="center", color=PLUS)
    c.label((8.35, 1.95), "{-}", pos="center", color=MINUS)
    # the table
    a = matrix(6, ring(6))
    assert a.sum() == 12
    table(c, 9.75, 4.75, a, cell=0.52)
    c.label((11.3, 0.95), r"E = \alpha + x\beta", pos="center")
