"""E2, Chapter 7: the time that a grain of one millimetre needs until it is gone, for five minerals."""

from _e2_07 import BACK, FINE, FULL, GREY, Ladder, figure, page, tint, words

H = 2.6
YEAR = 3.156e7
GRAINS = (("rock salt", 30, "30 seconds", "#0EA5E9"), ("gypsum", 3960, "1.1 hours", "#7C3AED"), ("calcite, limestone", 101 * 86400, "101 days", "#0F766E"),
          ("calcium feldspar", 207 * YEAR, "207 years", "#B45309"), ("sodium feldspar", 575000 * YEAR, "575,000 years", "#92400E"))
MARKS = ((1, "a second"), (3600, "an hour"), (86400, "a day"), (YEAR, "a year"), (1000 * YEAR, "1000 years"), (1e6 * YEAR, "a million years"))


@figure("e2-07-how-long-a-grain-lasts", size=(FULL, H), kind="graph",
        alt="Five level bars on a scale of powers of ten that goes from a second to a hundred million years. Rock salt 30 seconds, gypsum 1.1 hours, calcite 101 days, calcium feldspar 207 years, sodium feldspar 575,000 years.")
def draw(c):
    page(c, FULL, H)
    s = Ladder(c, 3.3, 12.6, 1.05, 0, 14)
    c.segment((3.3, 1.05), (12.9, 1.05), width=0.9)
    for k in range(15):
        c.segment((s.x(10.0**k), 0.97), (s.x(10.0**k), 1.05), width=0.6)
    for v, name in MARKS:
        x = s.x(v)
        c.segment((x, 0.88), (x, 5.95), color=tint(GREY, 0.65), width=0.6, layer=BACK)
        words(c, x, 0.62 if name != "a day" else 0.22, name, size=FINE)
        if name == "a day":
            c.segment((x, 0.4), (x, 0.88), color=tint(GREY, 0.65), width=0.6)
    for k, (name, sec, said, color) in enumerate(GRAINS):
        y = 5.45 - 0.95 * k
        c.polygon([(3.3, y - 0.27), (s.x(sec), y - 0.27), (s.x(sec), y + 0.27), (3.3, y + 0.27)], fill=tint(color, 0.55), color=color, width=1.0)
        words(c, 3.15, y, name, pos="left")
        if sec < 1e12:
            words(c, s.x(sec) + 0.15, y, said, pos="right")
        else:
            words(c, s.x(sec) - 0.15, y, said, pos="left")
    words(c, 0.1, 6.3, "until a grain of 1 mm is gone", pos="right")
