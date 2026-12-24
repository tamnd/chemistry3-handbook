"""F6, Chapter 10, fig:dye-look-first. Two sacks of blue powder with two labels; one line on the labels is the same."""

from _f6_10 import BLUE, FULL, GREY, SOURCE, bold, box, figure, page, sack, say, tint

LINES = (("where from", "from a field in Bihar", "from a works on the Rhine"), ("when", "1890", "1913"), ("filled by", "growers, a planter's factory", "workmen, clerks and more than a hundred chemists"),
         ("substance", "indigo", "indigo"), ("price", "?", "?"))


@figure("f6-10-look-here-first", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Two sacks. Beside them two labels with five lines. Where from: a field in Bihar, a works on the Rhine. When: 1890, 1913. Filled by: growers and a planter's factory; workmen and chemists. Substance: indigo, indigo. Price: two "
            "question marks. Only the line with the substance is the same, and it stands on a blue ground.")
def look(c):
    page(c, FULL, 2.6)
    sack(c, 1.25, 3.9, ["plant"], BLUE, 2.0, 2.5)
    sack(c, 1.25, 0.35, ["works"], BLUE, 2.0, 2.5)
    for y0, k in ((3.55, 1), (0.1, 2)):
        box(c, 2.7, y0, 13.3, y0 + 3.0, GREY, "#FBFCFD", 1.0)
        for n, line in enumerate(LINES):
            y = y0 + 2.62 - 0.55 * n
            same = line[1] == line[2] and line[1] != "?"
            if same:
                box(c, 2.85, y - 0.24, 13.15, y + 0.24, SOURCE, tint(SOURCE, 0.85), 1.4)
            say(c, 5.3, y, line[0], pos="left", color=GREY)
            say(c, 5.65, y, bold(line[k]) if same else line[k], pos="right", color=SOURCE if same else "ink")
