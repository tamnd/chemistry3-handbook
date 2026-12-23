"""E1, Chapter 2, fig:hai-iron. Dry hair on a scale of temperature (ramos2026): water leaves, and the ropes lose their shape."""

from _e1 import WATER, page
from _e1_02 import STRUT, tint

from chb.figlib import FILL, FULL, figure

HOT = "#BE123C"


@figure("e1-02-iron-and-its-limit", size=(FULL, 2.0), kind="graph",
        alt="A scale of temperature from 0 to 260 degrees Celsius. Below it marks for a warm room, the body and boiling water. Above it a blue bar up to 180 degrees, "
            "water leaves, and a red bar from 230 to 250 degrees, the ropes come apart.")
def iron(c):
    page(c, FULL, 2.0)

    def at(t):
        return 0.6 + 0.0452 * t
    y = 2.1
    c.rounded_rect(at(20), y + 0.15, at(180), y + 1.0, 0.08, color=WATER, width=0.9, fill=tint(WATER, 0.75), layer=FILL)
    c.text((at(100), y + 0.57), STRUT + "water leaves the hair", color="#075985")
    c.rounded_rect(at(230), y + 0.15, at(250), y + 1.0, 0.08, color=HOT, width=0.9, fill=tint(HOT, 0.6), layer=FILL)
    c.text((at(240), y + 1.95), STRUT + "the ropes come apart,", color=HOT)
    c.text((at(240), y + 1.42), STRUT + "and stay so", color=HOT)
    c.arrow((at(0), y), (at(272), y), color="ink", width=1.3)
    for t in range(0, 261, 20):
        c.segment((at(t), y), (at(t), y - (0.18 if t % 100 == 0 else 0.1)), color="ink", width=0.9)
    for t in (0, 100, 200):
        c.text((at(t), y - 0.45), STRUT + str(t))
    c.text((at(275), y), STRUT + "°C", pos="right", gap=0)
    for t, words in ((21, "a room"), (37, "a body"), (100, "water boils")):
        z = y - (1.5 if t == 37 else 1.0)
        c.path([(at(t), y - (0.1 if t < 100 else 0.7)), (at(t), z + 0.2)], color="muted", width=0.7)
        c.circle((at(t), y), 0.06, color=None, fill="ink")
        c.text((at(t), z), STRUT + words, color="mutedtext")
