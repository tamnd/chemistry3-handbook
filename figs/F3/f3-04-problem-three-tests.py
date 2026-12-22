"""F3, Chapter 4, fig:tru-problem-three-tests. Three tests of one scale that shows 2 percent too much, for a problem."""

from _f3_04 import READ, kitchen_scale, tint

from chb.figlib import FULL, figure

FACTOR = 1.02
CUP, BOX, STANDARD = 96.3, 150.0, 200.0
SHOWN = [round(FACTOR * m, 1) for m in (CUP, BOX, CUP + BOX, STANDARD)]
assert SHOWN == [98.2, 153.0, 251.2, 204.0]
W = 4.0


def load(c, x, top, what):
    if what == "cup":
        c.polygon([(x - 0.75, top), (x + 0.75, top), (x + 0.95, top + 1.5), (x - 0.95, top + 1.5)], fill=tint(READ, 0.6),
                  color=READ, width=0.9)
    elif what == "box":
        c.polygon([(x - 0.85, top), (x + 0.85, top), (x + 0.85, top + 1.2), (x - 0.85, top + 1.2)], fill=tint("#8A5A00", 0.6),
                  color="#8A5A00", width=0.9)
    else:
        c.polygon([(x - 0.7, top), (x + 0.7, top), (x + 0.7, top + 1.3), (x - 0.7, top + 1.3)], fill=tint("muted", 0.5),
                  color="ink", width=0.9)
        c.polygon([(x - 0.3, top + 1.3), (x + 0.3, top + 1.3), (x + 0.4, top + 1.75), (x - 0.4, top + 1.75)],
                  fill=tint("muted", 0.5), color="ink", width=0.9)
        c.text((x, top + 0.65), "200", pos="center")


@figure("f3-04-problem-three-tests", size=(FULL, 1.6), kind="apparatus",
        alt="Five kitchen scales in three groups. Test 1: an empty pan, display 0.0 grams. Test 2: a cup, 98.2 grams, a box, "
            "153.0 grams, and the cup and the box together, 251.2 grams. Test 3: a standard of 200.0 grams, display "
            "204.0 grams.")
def problem_three_tests(c):
    places = [(0, "0.0 g", ()), (5.4, "98.2 g", ("cup",)), (9.8, "153.0 g", ("box",)), (14.2, "251.2 g", ("cup", "box")),
              (19.6, "204.0 g", ("standard",))]
    for x, words, what in places:
        top = kitchen_scale(c, x, 0, words, w=W)
        for k, name in enumerate(what):
            load(c, x + (0 if len(what) == 1 else -0.9 + 1.85 * k), top, name)
    for x in (2.7, 16.9):
        c.segment((x, 0), (x, 4.7), color="muted", width=0.6)
    for x, words in ((0, "test 1"), (9.8, "test 2"), (19.6, "test 3")):
        c.text((x, 4.45), words, pos="center")
