"""F4, Chapter 7, fig:arr-one-way. Methane burns in a small box until no methane is left."""

from _f4_tags import page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

H = 2.45
BEFORE = {"CH4": 3, "O2": 7}
AFTER = ch.react(BEFORE, {"CH4": 1, "O2": 2}, {"CO2": 1, "H2O": 2})
assert AFTER == {"O2": 1, "CO2": 3, "H2O": 6}


@figure("f4-07-one-way", size=(FULL, H), aspect="auto", kind="particles",
        alt="Two boxes with an arrow between them. The box on the left has 3 molecules of methane and 7 of oxygen. The box on "
            "the right has 3 of carbon dioxide, 6 of water and 1 of oxygen that is left.")
def one_way(c):
    page(c, FULL, H)
    w = 5.4
    for x, contents, seed in ((0.1, BEFORE, 4), (2.54 * FULL - 0.1 - w, AFTER, 7)):
        v = ch.box(c, x, 1.0, x + w, 6.05)
        ch.fill(c, v, contents, r=0.25, seed=seed, gap=0.12)
        ch.key(c, (x + 0.35, 0.42), contents, r=0.17, step=1.85, count=True)
    m = 2.54 * FULL / 2
    c.path([(m - 0.85, 3.5), (m + 0.85, 3.5)], width=1.2, arrow="->")
