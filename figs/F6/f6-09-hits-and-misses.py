"""F6, Chapter 9, fig:crd-hits-misses. Fifteen forecasts as fifteen squares: three with a description, ten bare weights and two gases."""

from _f6_09 import FULL, GREY, INK, SOURCE, figure, page, rows, say, tint

DATA = rows("data/F6/fifteen-forecasts/extract/forecasts.csv")
GROUPS = (("with a full description", [r for r in DATA if r["described"] == "yes"]), ("only a weight and a place", [r for r in DATA if r["described"] == "no" and r["weight_foretold"]]),
          ("two light gases", [r for r in DATA if not r["weight_foretold"]]))
HITS = sum(1 for r in DATA if r["in_place_today"])
assert (len(DATA), HITS) == (15, 8)


@figure("f6-09-hits-and-misses", size=(FULL, 1.6), aspect="auto", kind="graph",
        alt="Fifteen squares. The first three are dark, with the names Sc, Ga and Ge: described in full and found. Of the next ten, five are pale blue with Tc, Re, Po, Fr and Pa, and five are empty with a cross. The last two, the light gases, are empty with a cross.")
def score(c):
    page(c, FULL, 1.6)
    x, s = 0.1, 0.72
    for title, group in GROUPS:
        group = sorted(group, key=lambda r: not r["in_place_today"])
        start = x
        for r in group:
            hit, dark = bool(r["in_place_today"]), r["described"] == "yes"
            c.rounded_rect(x, 1.75, x + s, 1.75 + s, 0.06, color=SOURCE if hit else GREY, width=1.1, fill=SOURCE if dark else tint(SOURCE, 0.8) if hit else "white")
            if hit:
                say(c, x + s / 2, 1.75 + s / 2, r["in_place_today"], color="white" if dark else SOURCE, size="small")
            else:
                for a, b in ((0.22, 0.5), (0.5, 0.22)):
                    c.segment((x + a, 1.97), (x + b, 2.25), color=GREY, width=1.4)
            say(c, x + s / 2, 1.42, r["weight_foretold"], color=GREY)
            x += s + 0.09
        c.path([(start, 2.62), (start, 2.75), (x - 0.09, 2.75), (x - 0.09, 2.62)], color=GREY, width=0.9)
        if group[0]["weight_foretold"]:
            say(c, (start + x - 0.09) / 2, 3.1, title, color=INK) if title[0] == "o" else say(c, start, 3.1, title, pos="right", color=INK)
        else:
            say(c, x - 0.09, 3.1, title, pos="left", color=INK)
        x += 0.42
    say(c, 0.1, 0.6, "blue: an element in this family", pos="right", color=GREY)
    say(c, 5.6, 0.6, "cross: nobody there", pos="right", color=GREY)
    say(c, 13.36, 0.6, f"{HITS} of {len(DATA)}", pos="left", size="small")
