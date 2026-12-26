"""O3, Chapter 14: sixty years."""

from _o3_14 import dates
from _o3_14_draw import FULL, page, GREY, PASS, VALLEY, words, figure


@figure("o3-14-sixty-years", size=(FULL, 3.6), aspect="auto", kind="story",
        alt="A line of years from 1935 to 2025. Above it stand the papers about the pass: 1949, 1965, 1966, 1974 and 2020. "
            "Below it stand the ones about the valley: 1962, 1969, 1980, 1982 and 2013. The idea of 1939 and the four papers "
            "of 1983 have grey points, and the computation of 1997 has points on both sides.")
def sixty_years(c):
    page(c, FULL, 3.6)
    at = lambda t: 0.6 + (t - 1935) / 90 * 12.2
    y0 = 4.55
    c.arrow((0.3, y0), (13.2, y0), color=GREY, width=1.2)
    for t in range(1940, 2021, 10):
        c.segment((at(t), y0 - 0.07), (at(t), y0 + 0.07), color=GREY, width=0.8)
    have = {int(r["year"]): r["looks_at"] for r in dates()}
    inks = {"pass": PASS, "valley": VALLEY, "idea": GREY, "talk": GREY, "both": "ink"}
    over = ((1939, 1.05, 5.75, ["the idea of a", "shared charge"]), (1949, 2.75, 7.25, ["350 times,", "the lost hand"]), (1965, 4.35, 5.75, ["way in,", "way out"]), (1966, 6.0, 7.25, ["groups under", "the cage"]),
            (1974, 7.4, 5.75, ["885 with a", "methyl group"]), (1997, 9.55, 5.75, ["both are", "computed"]), (2020, 12.0, 5.75, ["from no hand", "to one hand"]))
    under = ((1962, 2.7, 3.1, ["ions in the", "great cold"]), (1969, 4.75, 1.55, ["one line", "at $-159$ °C"]), (1980, 6.2, 3.1, ["one heavy", "hydrogen"]), (1982, 7.45, 1.55, ["one line", "at 5 K"]),
             (1983, 8.6, 3.1, ["four papers", "in one journal"]), (2013, 11.1, 3.1, ["the crystal", "at 40 K"]))
    for part, s in ((over, 1), (under, -1)):
        for t, x, y, say in part:
            ink = inks[have[t]]
            c.segment((at(t), y0), (x, y - 0.25 if s > 0 else y + 0.85), color=ink, width=0.7)
            c.circle((at(t), y0), 0.1, fill=ink, color="white", width=0.6, layer=6)
            words(c, x, y + (0.94 if s > 0 else 0.55), r"\textbf{" + str(t) + "}", ink)
            words(c, x, y + (0.52 if s > 0 else 0.13), say[0])
            words(c, x, y + (0.1 if s > 0 else -0.29), say[1])
    words(c, 13.3, 8.6, "evidence about the pass", PASS, "left")
    words(c, 13.3, 0.5, "evidence about the valley", VALLEY, "left")
