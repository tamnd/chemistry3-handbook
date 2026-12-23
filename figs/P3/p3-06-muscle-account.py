"""P3, Chapter 6, fig:gib-muscle-account. One gram of glucose in a leg: the most work, a quarter of it, and the heat."""

from _p3_06 import FREE, HEAT, STOCK, WORK, border, crossing, page, say, tint
from _p3_border import balance

from chb.figlib import FULL, figure

H = 2.7
M = 180.16
G, E = 2883.2 / M, 2805.0 / M
W = 0.25 * G
Q = E - W
assert [round(x, 1) for x in (G, E, W, Q)] == [16.0, 15.6, 4.0, 11.6]
balance([-W, -Q], -E, 1e-9)


@figure("p3-06-muscle-account", size=(FULL, H), kind="drawing",
        alt="Left a bar of 16.0 kilojoules, the most work of one gram of glucose, with a quarter marked. Right a border around a leg at 37 degrees Celsius: glucose and oxygen go in, carbon dioxide and water go out, 4.0 kilojoules leave as work "
            "and 11.6 as heat. Inside: delta H is minus 15.6 kilojoules.")
def leg(c):
    page(c, FULL, H)
    k, y0, x = 0.27, 0.9, 1.6
    c.polygon([(x - 0.7, y0), (x + 0.7, y0), (x + 0.7, y0 + k * G), (x - 0.7, y0 + k * G)], fill=tint(FREE, 0.75), color=FREE, width=0.9)
    c.polygon([(x - 0.7, y0), (x + 0.7, y0), (x + 0.7, y0 + k * W), (x - 0.7, y0 + k * W)], fill=tint(WORK, 0.45), color=WORK, width=0.9)
    say(c, x, y0 + k * W / 2, "a quarter")
    say(c, x, y0 + k * (G + W) / 2, "16.0 kJ")
    c.segment((x - 1.2, y0), (x + 1.2, y0), color=STOCK, width=0.9)
    say(c, x, y0 + k * G + 0.8, "the most work", FREE)
    say(c, x, y0 + k * G + 0.35, r"$-\Delta G^\circ$ of 1 g", FREE)
    s = border(c, 7.9, 3.55, 3.6, 2.6, name="a leg, 37 °C", stock=["one gram of glucose", r"$\Delta H = -15.6$ kJ"])
    crossing(c, s, "left", "matter", 1, words="glucose, oxygen", at=0.45, length=2.6, inside=0.25)
    crossing(c, s, "left", "matter", -1, words="water, $\\mathrm{CO_2}$", at=-0.55, length=2.6, inside=0.25)
    crossing(c, s, "right", "work", -W, unit="kJ", full=1.35 * E, digits=1, at=0.5, length=2.0, inside=0.25)
    crossing(c, s, "right", "heat", -Q, unit="kJ", full=1.35 * E, digits=1, at=-0.5, length=2.0, inside=0.25)
    say(c, 11.0, 1.6, "you sweat", HEAT)
