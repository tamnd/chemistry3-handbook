"""F6, Chapter 12, fig:brd-look-first. Two strips of one field, with one ear for each bushel of an acre."""

from _f6_12 import FIELD, FULL, GREY, W, figure, page, rows, say, stand

CROP = {r["what"]: float(r["value"]) for r in rows("four-numbers.csv")}
LEFT, RIGHT = round(CROP["yield at Rothamsted without manure"]), round(CROP["yield at Rothamsted with saltpetre"])
assert (LEFT, RIGHT) == (12, 36)


@figure("f6-12-look-here-first", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Two strips of brown ground of the same length with wheat on them. On the left one stand 12 ears, far apart, and under it: nothing added, thirteen years. On the right one stand 36 ears, close together, and under it: something added, thirteen years. "
            "Above both: one ear for one bushel from an acre.")
def look(c):
    page(c, FULL, 1.75)
    stand(c, 0.1, 6.45, 1.25, LEFT, 2.2)
    stand(c, 7.0, W - 0.1, 1.25, RIGHT, 2.2)
    say(c, 3.27, 0.48, "nothing added, thirteen years", size="small")
    say(c, 10.18, 0.48, "something added, thirteen years", color=FIELD, size="small")
    say(c, W / 2, 4.15, "one ear stands for one bushel from an acre", color=GREY)
