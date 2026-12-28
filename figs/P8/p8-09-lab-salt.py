"""P8, Chapter 9: six cups with more and more salt, and the dish on its slope."""

from _p8_09 import BACK, EDGE, FULL, GLASS, GREY, HEAD, METAL, figure, math, page, rect, says, tint, turn, words

YELLOW = "#EAB308"
SALT = ("0", "0.2", "0.4", "0.6", "0.8", "1.0")
S = 0.19                                     # centimetres of the page for each centimetre of the table


def cup(c, x, y, w, h, level, name, amount):
    at = lambda t: w / 2 * (0.78 + 0.22 * t)  # noqa: E731
    c.path([(x - at(0), y), (x + at(0), y), (x + at(level), y + level * h), (x - at(level), y + level * h)], closed=True, color=None,
           fill=tint(YELLOW, 0.6), layer=BACK)
    c.segment((x - at(level), y + level * h), (x + at(level), y + level * h), color=EDGE, width=0.8)
    c.path([(x - at(1), y + h), (x - at(0), y), (x + at(0), y), (x + at(1), y + h)], color=GLASS, width=1.6)
    c.rounded_rect(x - 0.36, y + 0.72, x + 0.36, y + 1.24, 0.04, color="ink", width=0.6, fill="white")
    words(c, x, y + 0.98, name)
    for k in range(amount):                  # one small square for each 0.2 g
        u = x + 0.17 * (k - (amount - 1) / 2)
        rect(c, u - 0.06, y + h + 0.25, u + 0.06, y + h + 0.37, GREY, 0.7, "white")


@figure("p8-09-lab-salt", size=(FULL, 2.75), kind="apparatus",
        alt="On the left six plastic cups in a row with the same yellow liquid, marked 0, 0.2, 0.4, 0.6, 0.8 and 1.0 for the grams of salt. On the "
            "right a flat dish on a slope: its lower edge lies in a tray with an edge, its upper edge rests on a cup that stands upside down. A drop "
            "creeps down the dish from the start line to the finish line, 5 centimetres.")
def lab(c):
    page(c, FULL, 2.75)
    table = 1.75
    c.segment((0.15, table), (13.3, table), color=METAL, width=1.6)
    for k, n in enumerate(SALT):
        cup(c, 0.75 + 1.14 * k, table, 1.0, 1.75, 0.28, n, k)
    words(c, 3.6, 4.55, "salt, one small square for each 0.2 g", colour="mutedtext")
    words(c, 3.6, 1.3, "grams of salt in 3 mL of water")
    words(c, 3.6, 0.85, "with 4 mL of washing-up liquid")
    # the tray, the cup and the dish
    c.path([(7.5, table + 0.5), (7.65, table + 0.06), (13.0, table + 0.06), (13.15, table + 0.5)], color=METAL, width=2.4)
    low, high = (7.95, table + 0.2), 1.75
    long = 20 * S
    angle = math.degrees(math.asin((high + 0.02 - 0.1) / long))
    top = turn(low, angle, long, 0)
    x = top[0] - 0.42
    c.path([(x - 0.5, table + 0.1), (x - 0.39, table + high - 0.02), (x + 0.39, table + high - 0.02), (x + 0.5, table + 0.1)], color=GLASS, width=1.6)
    c.path([turn(low, angle, -0.12, 0.4), low, top, turn(low, angle, long + 0.12, 0.4)], color=GREY, width=2.2)
    start, finish = long - 1.0, long - 1.0 - 5 * S
    for u, t in ((start, "start"), (finish, "finish")):
        c.segment(turn(low, angle, u, -0.02), turn(low, angle, u, 0.5), color=HEAD, width=1.2)
    front = [turn(low, angle, start - 0.62 + 0.62 * t / 12, 0.05 + 0.17 * math.sin(math.pi * min(1, 0.25 + t / 12))) for t in range(13)]
    c.path([turn(low, angle, start - 0.68, 0.03), *front, turn(low, angle, start, 0.03)], closed=True, color=EDGE, width=0.8, fill=tint(YELLOW, 0.3))
    p = turn(low, angle, start, 0.55)
    words(c, p[0] + 0.1, p[1] + 0.25, "start", colour=HEAD)
    p = turn(low, angle, finish, 0.55)
    words(c, p[0] - 0.2, p[1] + 0.25, "finish, 5 cm on", pos="left", colour=HEAD)
    c.path([turn(low, angle, 0.95, 0.35), turn(low, angle, 0.35, 0.35)], arrow="->", width=1.1, color="muted")
    words(c, 9.1, 1.3, "tray")
    words(c, 12.95, 5.3, "dish on a slope", pos="left")
    c.segment((x + 0.1, table), (x + 0.1, 1.45), color="muted", width=0.6)
    words(c, x + 0.1, 1.08, ["cup, upside", "down"])
    words(c, 0.15, 6.55, "On each cup: LAB, DO NOT DRINK", pos="right", colour="mutedtext")
    says(c, 13.3, 6.55, "drawn, nobody has done it yet")
