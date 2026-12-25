"""P5, Chapter 4, fig:shk-light-atom. A hydrogen atom on a carbon atom, a chlorine atom and a wall, and how far each one swings."""

from _p5_04 import (
    BACK,
    FULL,
    GREY,
    SHAKE,
    SPRING,
    atom,
    figure,
    math,
    page,
    say,
    says,
    tint,
)

H = 2.85
HYDROGEN = 1.0078
SCALE = 0.0125                               # cm of the page for 1 pm of a bond
LARGER = 20


def swing(partner):
    """The line for 480 N/m, and the spread of both atoms in the lowest state in pm, the partner first."""
    m = HYDROGEN if partner is None else partner * HYDROGEN / (partner + HYDROGEN)
    place = SPRING * math.sqrt(480 / m)
    spread = 7.7 * math.sqrt(0.97959 * 2885.98 / (m * place))
    return place, spread * m / partner if partner else 0.0, spread * m / HYDROGEN


def bar(c, x, y, long, colour):
    c.segment((x - long, y), (x + long, y), color=colour, width=2.2)
    for s in (-1, 1):
        c.segment((x + s * long, y - 0.1), (x + s * long, y + 0.1), color=colour, width=1.0)


@figure("p5-04-light-atom-on-a-heavy-wall", size=(FULL, H), kind="drawing",
        alt="Three rows. A hydrogen atom on a carbon atom, on a chlorine atom and on a wall. The bar under the hydrogen is nearly equally long in all three rows, 7.2, 7.5 and 7.6 picometres. The bar under the carbon is short, 0.6, the one under the chlorine is only a stroke, 0.2, and the wall has none. The lines stand at 2960, 2884 and 2843 per centimetre.")
def draw(c):
    page(c, FULL, H)
    for k, (name, symbol, mass, bond) in enumerate((("a carbon atom, 12 u", "C", 12.0, 109), ("a chlorine atom, 35 u", "Cl", 34.969, 127), ("a wall", "", None, 118))):
        y = 5.9 - 1.95 * k
        place, heavy, light = swing(mass)
        assert round(place) in (2960, 2883, 2884, 2843), place
        x = 4.9
        h = x + SCALE * bond
        say(c, 0.2, y, name, size="normalsize")
        c.segment((x, y), (h, y), color=GREY, width=2.0, layer=BACK)
        if mass:
            atom(c, x, y, symbol, 0.36)
            bar(c, x, y - 0.65, heavy * SCALE * LARGER / 2, GREY)
            say(c, x, y - 1.0, f"{heavy:.1f} pm", pos="center", color=GREY)
        else:
            c.polygon([(x - 0.35, y - 0.6), (x, y - 0.6), (x, y + 0.6), (x - 0.35, y + 0.6)], color="ink", width=0.8, fill=tint(GREY, 0.6))
        atom(c, h, y, "H", 0.22)
        bar(c, h, y - 0.65, light * SCALE * LARGER / 2, SHAKE)
        say(c, h, y - 1.0, f"{light:.1f} pm", pos="center", color=SHAKE)
        say(c, 9.6, y, f"line at {place:.0f} cm⁻¹", size="normalsize")
    says(c, 13.3, 0.2, "calculated for 480 N/m")
