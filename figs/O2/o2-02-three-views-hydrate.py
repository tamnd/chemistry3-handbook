"""O2, Chapter 2, fig:add-three-views. Ethanal in water: what you see, what the particles do, what the symbols say."""

from _o2_02 import FULL, STRUT, card, ce, figure, glass, page, say, sk

from chb.figlib import elements as el

COLOURS = "real"
H = 2.75
CARBON, OXYGEN, HYDROGEN = 0.27, 0.26, 0.15
CAME = "#7A0A0A"           # the oxygen atom of the water molecule that comes in


def balls(c, x, y, atoms):
    """atoms are (symbol, x, y, came): the first ones lie at the back."""
    for s, u, v, came in atoms:
        r = {"C": CARBON, "O": OXYGEN, "H": HYDROGEN}[s]
        if came:
            c.circle((x + u, y + v), r, color="ink", width=0.5, fill=CAME)
        else:
            el.atom(c, (x + u, y + v), s, r=r, show="none")


def water(c, x, y, came=False):
    balls(c, x, y, [("H", -0.27, -0.2, 0), ("H", 0.27, -0.2, 0), ("O", 0, 0, came)])


@figure("o2-02-three-views-hydrate", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three fields. What you see: a glass with a clear liquid, before and after. What the particles do: an ethanal molecule and a water "
            "molecule with a dark oxygen atom come together, and the product has two OH groups on one carbon atom; the arrows go both ways, "
            "and a second water molecule stands by. What the symbols say: the skeletal formula of ethanal plus water in balance with ethane-1,1-diol, "
            "with the constant 1.2 at 25 degrees Celsius.")
def three_views(c):
    page(c, FULL, H)
    for x0, x1, t in ((0.05, 3.55, "What you see"), (3.75, 9.0, "What the particles do"), (9.2, 13.4, "What the symbols say")):
        card(c, x0, 0.65, x1, 6.9)
        c.text(((x0 + x1) / 2, 0.3), STRUT + t)
    glass(c, 0.8, 4.15, 2.0, 2.3)
    glass(c, 0.8, 1.2, 2.0, 2.3)
    say(c, 1.8, 5.1, "before")
    say(c, 1.8, 2.15, "after")
    y = 5.55
    balls(c, 5.05, y, [("H", -0.72, 0.02, 0), ("H", -0.5, -0.5, 0), ("H", -0.32, 0.36, 0), ("H", 0.42, -0.38, 0), ("O", 0.3, 0.42, 0), ("C", -0.36, -0.12, 0), ("C", 0.08, 0.0, 0)])
    water(c, 6.6, y + 0.1, came=True)
    water(c, 8.2, y + 0.5)
    say(c, 5.0, y - 1.05, "ethanal")
    say(c, 7.4, y - 1.05, "water")
    c.arrow((6.2, 4.1), (6.2, 3.3), width=0.9)
    c.arrow((6.5, 3.3), (6.5, 4.1), width=0.9)
    y = 2.35
    balls(c, 5.7, y, [("H", -0.72, 0.02, 0), ("H", -0.5, -0.5, 0), ("H", -0.32, 0.36, 0), ("H", 0.0, 0.92, 0), ("H", 0.88, -0.5, 0), ("O", 0.24, 0.62, 0),
                      ("O", 0.6, -0.28, 1), ("C", -0.36, -0.12, 0), ("C", 0.12, 0.12, 0), ("H", 0.1, -0.24, 0)])
    water(c, 8.0, y + 0.2)
    say(c, 6.3, y - 1.05, "a molecule of the hydrate")
    y = 5.6
    sk(c, "ethanal", 10.4, y)
    c.text((11.55, y), "$+$")
    c.text((12.35, y), ce("H2O"))
    c.arrow((11.2, 4.65), (11.2, 3.85), width=0.9)
    c.arrow((11.5, 3.85), (11.5, 4.65), width=0.9)
    sk(c, "ethane-1-1-diol", 11.35, 2.9)
    c.text((11.3, 1.25), r"$K_\mathrm{h} = 1.2$ at 25 °C")
