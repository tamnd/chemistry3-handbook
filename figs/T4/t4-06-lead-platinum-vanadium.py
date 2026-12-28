"""T4, Chapter 6, Section 1. Three carriers of oxygen on a line of time."""

from _t4_06 import FULL, GREY, METAL, RIGHT, WRONG, figure, page, says, tint, words

H = 2.45


@figure("t4-06-lead-platinum-vanadium", size=(FULL, H), kind="story",
        alt="A line of time from 1740 to 1940 with three points. 1746, rooms of lead: cheap, but the acid is thin. 1831, platinum: strong acid, but the metal is dear and is poisoned. 1901 and the 1920s, vanadium oxide: cheap and hard to poison, but it needs 420 degrees Celsius. What was better stands below the line and what was worse above it.")
def way(c):
    page(c, FULL, H)
    def at(year):
        return 0.8 + 11.6 * (year - 1740) / 200
    c.path([(0.5, 3.0), (13.0, 3.0)], arrow="->", width=1.3)
    for year, tx, name, worse, better in ((1746, 1.75, "rooms of lead", ["The acid is thin.", "The rooms are huge."], ["Acid gets cheap."]), (1831, 6.05, "platinum", ["The metal is dear", "and gets poisoned."], ["Strong acid, straight", "from the gas."]), (1901, 10.7, "vanadium oxide", ["It sleeps below", "about 420 °C."], ["Cheap, and hard", "to poison."])):
        x = at(year)
        c.circle((x, 3.0), 0.12, color="ink", width=1.2, fill="ink")
        words(c, x + 0.05, 3.35, str(year), pos="center" if year > 1750 else "right")
        words(c, tx, 5.3, name)
        words(c, tx, 4.45, worse, colour=WRONG)
        words(c, tx, 2.15, better, colour=RIGHT)
    c.segment((at(1920), 2.88), (at(1930), 2.88), color=GREY, width=3.0)
    words(c, at(1925) + 0.15, 3.35, "1920s", colour=GREY)
    words(c, 0.4, 1.0, "below the line: what was better", pos="right", colour=RIGHT)
    words(c, 0.4, 0.5, "above the line: what was worse", pos="right", colour=WRONG)
    says(c, 13.3, 0.5, "drawn after the history in the text")
