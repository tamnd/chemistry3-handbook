"""F6, Chapter 13, fig:nmt-people. Who did what in Oxford in 1940 and 1941, and the three names on the prize of 1945."""

from _f6_13 import FULL, GREY, SOURCE, bold, box, figure, page, rect, say, tint

ROWS = (("grew the mould", ["Ruth Callow, Claire Inayat, Betty Cooke, Peggy Gardner,", "Megan Lancaster, Patricia McKegney"]), ("built the vessels, measured", ["Norman Heatley"]),
        ("tried it on animals", ["Margaret Jennings, Howard Florey"]), ("gave it to the sick", ["Mary Ethel Florey"]), ("led the work", ["Howard Florey, Ernst Chain"]))


@figure("f6-13-penicillin-people", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="A table of work and names in Oxford. Grew the mould: Ruth Callow, Claire Inayat, Betty Cooke, Peggy Gardner, Megan Lancaster, Patricia McKegney. Built the vessels: Norman Heatley. Animals: Margaret Jennings, Howard Florey. "
            "The sick: Mary Ethel Florey. Led the work: Howard Florey, Ernst Chain. The last row has the prize: Alexander Fleming, Ernst Chain, Howard Florey.")
def people(c):
    page(c, FULL, 2.6)
    y = 6.5
    for k, (what, names) in enumerate(ROWS):
        h = 1.1 if len(names) > 1 else 0.86
        rect(c, 0.05, y - h, 13.4, y, None, "#F6F7F9" if k % 2 == 0 else "white", 0)
        say(c, 0.2, y - h / 2, what, pos="right", color=GREY)
        say(c, 4.6, y - h / 2 + 0.21 * (len(names) - 1), names, pos="right")
        y -= h
    box(c, 0.05, 0.75, 13.4, 1.65, SOURCE, tint(SOURCE, 0.88), 1.4)
    say(c, 0.2, 1.2, bold("the prize of 1945"), pos="right", color=SOURCE)
    say(c, 4.6, 1.2, bold("Alexander Fleming, Ernst Chain, Howard Florey"), pos="right", color=SOURCE)
    say(c, 13.4, 0.35, "from two pages of Oxford and the page of the prize; the list is not complete", pos="left", color=GREY)
