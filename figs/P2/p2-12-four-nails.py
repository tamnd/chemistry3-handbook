"""P2, Chapter 12, fig:cor-four-nails. Four nails after a week, as the two halves let us expect. Drawn, not measured."""

from _p2_12 import IRON, RUST, WATER, crumbs, glass, liquid

from chb.figlib import FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them


def nail(c, x, y, colour, length=2.5):
    c.path([(x - 0.24, y + length), (x + 0.24, y + length), (x + 0.24, y + length - 0.1), (x + 0.09, y + length - 0.1),
            (x + 0.09, y + 0.3), (x, y), (x - 0.09, y + 0.3), (x - 0.09, y + length - 0.1), (x - 0.24, y + length - 0.1)],
           closed=True, width=0.5, fill=colour)


@figure("p2-12-four-nails", size=(FULL, 2.75), kind="drawing",
        alt="Four jars with an iron nail in each. In salt water the nail is brown and much rust lies on the floor. In tap "
            "water it is brown with less rust. In vinegar the nail is thinner without a brown crust, and gas bubbles rise from it. In "
            "boiled water under a layer of oil the nail is bright.")
def nails(c):
    jars = (("salt water", "most rust"), ("tap water", "rust"), ("vinegar", "thinner, no crust"),
            ("boiled, under oil", "nearly as before"))
    for n, (name, end) in enumerate(jars):
        x = 3.7 * n
        colour = WATER if n != 2 else "#D9C27A"
        liquid(c, x, 0, x + 2.7, 2.9, colour, 0.75)
        if n == 3:
            liquid(c, x, 2.9, x + 2.7, 3.25, "#D8B23A", 0.35)
        glass(c, x, 0, x + 2.7, 3.6)
        nail(c, x + 1.35, 0.18, (tint(RUST, 0.05), tint(RUST, 0.3), tint(IRON, 0.35), tint(IRON, 0.35))[n],
             2.5 if n != 2 else 2.35)
        if n < 2:
            crumbs(c, x + 0.35, x + 2.35, 0, (0.5, 0.18)[n], n=(150, 60)[n], seed=20 + n)
            crumbs(c, x + 1.12, x + 1.58, 0.7, (1.7, 0.9)[n], n=(60, 22)[n], seed=30 + n, size=(0.04, 0.09))
        if n == 2:
            for a, b in ((0.95, 0.9), (1.02, 1.6), (1.72, 1.25), (1.78, 2.1), (0.9, 2.35), (1.7, 2.6)):
                c.circle((x + a, b), 0.06, width=0.5, fill="white")
        c.text((x + 1.35, 4.15), name)
        c.text((x + 1.35, -0.42), end, color="muted")
