"""T4, Chapter 14, fig:rtk-accidents-on-a-line. The deadly accidents with stores and loads of one salt from 1921 to 2020, data/T4/accidents-by-year."""

from _t4_14 import AIR, BACK, FULL, GREY, MARK, MASS, figure, layer, page, rect, says, tint, words, years

NAMED = {"Oppau": (0, "Oppau"), "Texas City": (0, "Texas City"), "Toulouse": (0, "Toulouse"), "Beirut": (0, "Beirut")}


@figure("t4-14-accidents-on-a-line", size=(FULL, 2.0), kind="drawing",
        alt="A line of years from 1921 to 2020 with 20 marks. There are three in the 1920s, none in the 1930s, three in the 1940s, one in each of the next three decades, none from 1981 to 1990, and eleven after 1990. Oppau 1921, Texas City 1947, Toulouse 2001 and Beirut 2020 have names.")
def views(c):
    page(c, FULL, 2.0)

    def at(y):
        return 0.6 + 12.4 * (y - 1920) / 101

    for a, b in ((1925, 1941), (1973, 1993)):
        rect(c, at(a), 1.45, at(b), 2.35, colour=None, fill=AIR, k=0.85, layer=BACK)
        words(c, at((a + b) / 2), 1.9, "quiet", colour="mutedtext")
    c.segment((at(1920), 1.45), (at(2021), 1.45), color="ink", width=1.2)
    for y in range(1920, 2021, 10):
        c.segment((at(y), 1.45), (at(y), 1.32), color="ink", width=1.0)
        if y % 20 == 0:
            words(c, at(y), 1.02, str(y))
    seen = {}
    for y, name, _ in years():
        if y < 1921:
            continue
        k = seen[y] = seen.get(y, -1) + 1
        c.circle((at(y), 1.68 + 0.34 * k), 0.14, color=MASS, width=1.0, fill=tint(MASS, 0.4), layer=MARK)
        if name in NAMED:
            top = 3.0 if name in ("Toulouse",) else 3.6
            c.segment((at(y), 1.85 + 0.34 * k), (at(y), top - 0.2), color=GREY, width=0.7)
            words(c, at(y), top, f"{name} {y}", pos="left" if y > 2010 else "right" if y == 1921 else "center")
    says(c, 13.3, 0.35, "counted by the rule of the lab, one dot for each accident with deaths")
    words(c, 0.5, 4.5, "Stores and loads of ammonium nitrate", pos="right", gap=0)
