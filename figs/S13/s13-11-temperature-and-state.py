"""S13, Chapter 11, fig:fam-temperature-and-state. Four closed glasses at one temperature, here minus 20 °C."""

from _s13 import page
from _s13_11 import HALOGEN, NAMES, card

from chb.figlib import FULL, figure

T = -20.0
TINT = {"F": "#FEFCE8", "Cl": "#ECFCCB", "Br": "#FED7AA", "I": "#F3E8FF"}
FULLTONE = {"F": "#FDE68A", "Cl": "#BEF264", "Br": "#9A3412", "I": "#4B5563"}


def state(symbol, t):
    return "solid" if t < card(symbol).melting else "liquid" if t < card(symbol).boiling else "gas"


assert [state(s, T) for s in HALOGEN] == ["gas", "gas", "solid", "solid"]


def jar(c, x, y, symbol, t):
    """A closed jar with its content. A solid lies as pieces, a liquid has a level, and a gas is seen as a few dots."""
    how = state(symbol, t)
    c.rounded_rect(x - 1.0, y, x + 1.0, y + 2.6, 0.12, color="ink", width=1.2, fill=TINT[symbol] if how == "gas" else "white")
    if how == "gas":
        for u, v in ((-0.6, 0.5), (0.1, 0.9), (0.6, 0.4), (-0.3, 1.5), (0.5, 1.7), (-0.6, 2.2), (0.2, 2.3)):
            c.circle((x + u, y + v), 0.05, color="ink", fill="ink", width=0.3)
    elif how == "liquid":
        c.path([(x - 0.97, y + 0.03), (x + 0.97, y + 0.03), (x + 0.97, y + 0.9), (x - 0.97, y + 0.9)], closed=True, color=None, fill=FULLTONE[symbol])
    else:
        for u, v, w in ((-0.7, 0.05, 0.5), (-0.1, 0.05, 0.55), (0.45, 0.05, 0.45), (-0.4, 0.5, 0.5), (0.15, 0.5, 0.5)):
            c.path([(x + u, y + v), (x + u + w, y + v + 0.04), (x + u + w - 0.08, y + v + 0.42), (x + u + 0.06, y + v + 0.38)], closed=True, color="ink", width=0.7, fill=FULLTONE[symbol])
    c.path([(x - 0.6, y + 2.6), (x + 0.6, y + 2.6), (x + 0.6, y + 2.85), (x - 0.6, y + 2.85)], closed=True, color="ink", width=1.0, fill="#9CA3AF")
    c.text((x, y - 0.4), NAMES[symbol], pos="center")
    c.text((x, y - 0.85), how, pos="center", size="footnotesize", color="mutedtext")


@figure("s13-11-temperature-and-state", size=(FULL, 2.35), kind="drawing",
        alt="Four closed jars at minus 20 degrees Celsius. Fluorine and chlorine are gases, and bromine and iodine lie as solid pieces on the floor of their jars. A thermometer beside them stands at minus 20.")
def jars(c):
    page(c, FULL, 2.35)
    c.rounded_rect(0.75, 1.3, 1.15, 5.2, 0.18, color="ink", width=1.0, fill="white")
    c.circle((0.95, 1.15), 0.32, color="ink", width=1.0, fill="#DC2626")
    c.path([(0.87, 1.3), (1.03, 1.3), (1.03, 2.9), (0.87, 2.9)], closed=True, color=None, fill="#DC2626")
    c.label((0.95, 5.55), rf"{T:.0f}\ \mathrm{{^\circ C}}", pos="center", size="footnotesize")
    for k, s in enumerate(HALOGEN):
        jar(c, 3.1 + 2.95 * k, 1.75, s, T)
