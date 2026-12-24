"""F6, Chapter 9, fig:crd-never-found. The twelve forecasts without a description, and what is in their places today (stewart2018)."""

from _f6_09 import FULL, GREY, SOFT, TODAY, figure, page, rows, say

DATA = [r for r in rows("data/F6/fifteen-forecasts/extract/forecasts.csv") if r["described"] == "no"]
NAME = {"Tc": "technetium, 97", "Re": "rhenium, 186.2", "Po": "polonium, 209", "Fr": "francium, 223", "Pa": "protactinium, 231"}
assert len(DATA) == 12


@figure("f6-09-never-found", size=(FULL, 2.4), aspect="auto", kind="story",
        alt="Two tables with six rows each: the weight foretold, the place, and what is there today. 100 under manganese: technetium. 140 under molybdenum, 146 under niobium, 155 under cadmium, 170 under iodine and 175 under caesium: nobody. "
            "190 under manganese: rhenium. 212 under tellurium: polonium. 220 under caesium: francium. 235 under tantalum: protactinium. The ether and coronium: nothing.")
def never(c):
    page(c, FULL, 2.4)
    for side in (0, 1):
        x = 0.05 + 6.8 * side
        for dx, words in ((0.0, "weight"), (1.15, "place"), (4.1, "there today")):
            say(c, x + dx, 5.75, words, pos="right", color=GREY)
        for k, r in enumerate(DATA[6 * side:6 * side + 6]):
            y = 5.05 - 0.84 * k
            c.segment((x, y + 0.42), (x + 6.58, y + 0.42), color=SOFT, width=0.7)
            place, two = r["place"].split(", ")[0], "two steps" in r["place"]
            light = "lighter" in r["place"]
            say(c, x + 0.05, y, r["weight_foretold"] or "none", pos="right", color="ink" if r["weight_foretold"] else GREY, size="small" if r["weight_foretold"] else "footnotesize")
            say(c, x + 1.15, y + (0.18 if two or light else 0), [place, "two steps down"] if two else [place, "lighter than hydrogen"] if light else place, pos="right", lead=0.36)
            say(c, x + 4.1 + (0.3 if light else 0), y, NAME.get(r["in_place_today"], "nothing" if light else "nobody"), pos="right", color=TODAY if r["in_place_today"] else GREY)
