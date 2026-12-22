"""F2, Chapter 5, fig:mak-lost-salt. Check question: five places where salt can be after the pour."""

from _f2_05 import DEEP, PUSH, SALT, crumbs, flask, funnel, grains, rod

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


def mark(c, p, n):
    """The number of a place."""
    c.circle(p, 0.62, fill="white", color=PUSH, width=1.0)
    c.text(p, str(n), color=PUSH, gap=0)


@figure("f2-05-lost-salt-on-paper", size=(FULL, 2.8), kind="apparatus",
        alt="A bench after the pour with five numbered places. 1: grains in the weighing boat. 2: a film in the empty beaker. 3: a wet glass rod. 4: drops in the funnel, which stands "
            "in the neck of the flask. 5: a puddle on the bench beside the beaker, from a stream down the outside.")
def lost(c):
    c.view(-16, 15, -1.4, 17.6)
    c.segment((-15.5, 0), (14.5, 0), color="muted", width=0.9)
    c.path([(-15.0, 1.1), (-14.2, 0.05), (-10.6, 0.05), (-9.8, 1.1)], width=1.0)
    crumbs(c, -12.9, 0.08, 1.0, 0.25)
    grains(c, [(-11.8, 0.2), (-11.2, 0.2), (-13.9, 0.2), (-10.5, 0.4)], r=0.11, colour=SALT)
    mark(c, (-12.4, 2.6), 1)
    b = ch.glass.beaker(c, (-3.6, 0), 100)
    r = b.outline[-1][0]
    for s in (-1, 1):
        c.path([(-3.6 + s * r, 3.0), (-3.6 + s * (r - 0.2), 2.6), (-3.6 + s * (r - 0.2), 0.5), (-3.6 + s * (r - 0.9), 0.08), (-3.6 + s * (r - 0.25), 0.03), (-3.6 + s * r, 0.3)], closed=True, color=None, fill=DEEP)
    mark(c, (-3.6, 2.2), 2)
    c.path([(-3.6 - r - 0.1, 6.0), (-3.6 - r - 0.22, 3.4), (-3.6 - r - 0.1, 0.3)], color=DEEP, width=2.0, smooth=True)
    c.path([(-8.0, 0.04), (-7.4, 0.32), (-6.6, 0.3), (-6.15, 0.04)], closed=True, color=None, fill=DEEP)
    mark(c, (-7.7, 1.6), 5)
    rod(c, (0.8, 0.35), (4.4, 0.35), 0.17)
    c.circle((1.0, 0.16), 0.2, fill=DEEP, color=None)
    c.circle((2.3, 0.14), 0.16, fill=DEEP, color=None)
    mark(c, (2.6, 1.8), 3)
    flask(c, (9.4, 0), 100, volume=55, fill=DEEP)
    funnel(c, (9.4, 13.0), w=2.4, stem=2.6)
    for p in ((8.2, 14.75), (10.3, 14.4), (10.9, 15.2), (9.2, 13.4)):
        c.circle(p, 0.2, fill=DEEP, color=None)
    mark(c, (13.2, 14.6), 4)
