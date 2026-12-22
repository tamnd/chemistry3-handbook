"""P1, Chapter 1, fig:ato-mass-and-room. The mass of a mole and the room of an atom for three metals."""

from _p1_01 import ATOM, COPPER, GOLD, MARK, edge

from chb.figlib import FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them
METAL = (("aluminium", "Al", tint("ink", 0.72)), ("copper", "Cu", tint(COPPER, 0.35)), ("gold", "Au", tint(GOLD, 0.35)))
assert [round(edge(s)) for _, s, _ in METAL] == [255, 228, 257]
assert 7 < ATOM["Au"] / ATOM["Al"] < 7.5


@figure("p1-01-mass-and-room", size=(FULL, 2.5), kind="graph",
        alt="Left, three bars: one mole of aluminium weighs 27.0 g, of copper 63.5 g, of gold 197.0 g. Right, three "
            "squares with a ball in each, nearly alike: 255, 228 and 257 picometres.")
def mass_and_room(c):
    c.text((2.3, 5.0), "the mass of one mole", color=MARK)
    c.text((9.6, 5.0), "the room of one atom", color=MARK)
    c.segment((0, 0), (4.6, 0), width=1.0)
    for i, (name, s, colour) in enumerate(METAL):
        x, h = 0.25 + 1.5 * i, ATOM[s] / 50
        c.path([(x, 0), (x + 1.1, 0), (x + 1.1, h), (x, h)], closed=True, fill=colour, width=0.7)
        c.text((x + 0.55, h + 0.3), f"{ATOM[s]:.1f} g")
        c.text((x + 0.55, -0.35), name)
        a, m = edge(s) / 120, 7.0 + 2.6 * i
        c.path([(m - a / 2, 0.5), (m + a / 2, 0.5), (m + a / 2, 0.5 + a), (m - a / 2, 0.5 + a)], closed=True,
               width=0.8)
        c.circle((m, 0.5 + a / 2), a / 2, fill=colour, color=None)
        c.text((m, 3.0), f"{edge(s):.0f} pm")
        c.text((m, -0.35), name)
