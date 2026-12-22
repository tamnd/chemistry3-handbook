"""P2, Chapter 2, fig:sol-ion-pairs. Epsom salt and washing soda, before and after mixing: one pair leaves the water."""

from _p2_02 import CLEAR, IONS, MIXED, ion, places, view_box

from chb.figlib import BACK, FULL, figure

LEFT = ("Mg^2+", "SO4^2-")
WORDS = {"Mg^2+": "magnesium", "SO4^2-": "sulfate", "Na+": "sodium", "CO3^2-": "carbonate"}


def block(c, x, y):
    """Four units of magnesium carbonate on the floor of a box: two layers of four ions."""
    for i in range(4):
        for j in range(2):
            ion(c, (x + 1.0 * i, y + 1.0 * j), "Mg^2+" if (i + j) % 2 else "CO3^2-")


def spread(c, names, x0, y0, x1, y1, seed, pale=False):
    order = [n for n in names for _ in range(MIXED[n])]
    for n, p in zip(order, places(x0, y0, x1, y1, [IONS[n][0] for n in order], seed=seed, gap=0.12), strict=True):
        ion(c, p, n, pale)


@figure("p2-02-ion-pairs", size=(FULL, 2.55), kind="particles",
        alt="Two small boxes on the left. The upper one has four magnesium and four sulfate ions, the lower one eight "
            "sodium and four carbonate ions. After mixing, one large box: the sodium and the sulfate ions are still "
            "apart, and the four magnesium and the four carbonate ions sit together in a block on the floor.")
def ion_pairs(c):
    for y, names, seed in ((5.3, LEFT, 4), (0, ("Na+", "CO3^2-"), 9)):
        c.path([(0, y), (6.6, y), (6.6, y + 4.6), (0, y + 4.6)], color=None, closed=True, layer=BACK, fill=CLEAR)
        view_box(c, 0, y, 6.6, y + 4.6)
        spread(c, names, 0.1, y + 0.1, 6.5, y + 4.5, seed)
    c.path([(11.2, 0), (22.0, 0), (22.0, 9.9), (11.2, 9.9)], color=None, closed=True, layer=BACK, fill=CLEAR)
    view_box(c, 11.2, 0, 22.0, 9.9)
    spread(c, ("Na+", "SO4^2-"), 11.4, 2.5, 21.8, 9.8, 3)
    block(c, 15.1, 0.68)
    c.arrow((7.4, 5.0), (10.4, 5.0), width=1.2)
    c.text((8.9, 5.6), "pour")
    c.text((8.9, 4.2), "together")
    c.text((3.3, 10.45), "Epsom salt in water")
    c.text((3.3, -0.65), "washing soda in water")
    c.text((16.6, 10.45), "the mixture")
    for y, n in zip((8.6, 7.0, 5.4, 3.8), WORDS, strict=True):
        ion(c, (23.3, y), n)
        c.text((24.2, y), WORDS[n], pos="right", gap=0)
    c.text((22.7, 0.4), "not to scale", pos="right", gap=0, color="muted")
