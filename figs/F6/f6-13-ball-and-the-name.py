"""F6, Chapter 13, fig:nmt-ball. Four events in Honolulu, 1915 to 1922, and the two names of one method."""

from _f6_13 import FULL, GREY, SLIP, SOURCE, bold, box, dot, figure, page, say, tint, when


@figure("f6-13-ball-and-the-name", size=(FULL, 2.7), aspect="auto", kind="story",
        alt="A line of time from 1915 to 1923. 1915 Alice Ball solves the problem. 31 December 1916 she dies, nothing is printed. From 1920 on papers of Dean, in which her name is missing. 1922 the article of Hollmann with the words Ball's "
            "Method. A dashed bar over six or seven years says: no print names her.")
def ball(c):
    page(c, FULL, 2.7)
    base = 3.2
    at = when(c, 0.8, 12.6, base, 1915, 1923, range(1915, 1924))
    box(c, at(1915.6), base + 0.35, at(1922.3), base + 0.95, GREY, "white", 1.0, "dashed")
    say(c, (at(1915.6) + at(1922.3)) / 2, base + 0.65, "six or seven years in which no print names her", color=GREY)
    for year, x, y, name, words, col in ((1915.6, 0.1, 5.95, "1915", ["Alice Ball solves", "the problem"], SOURCE), (1916.99, 2.4, 1.65, "31 December 1916", ["she dies, 24 years old;", "nothing is printed"], GREY),
                                         (1920.3, 6.6, 1.65, "from 1920 on", ["papers of Dean; her", "name is missing"], SLIP), (1922.3, 9.5, 5.95, "1922", ["Hollmann prints", "``Ball's Method''"], SOURCE)):
        dot(c, at(year), base, "slip" if col == SLIP else "source", 0.12)
        up = y > base
        c.segment((at(year), base + 0.12 if up else base - 0.6), (at(year), y - 1.12 if up else y + 0.32), color=col, width=1.0)
        say(c, x, y, [bold(name), *words], pos="right", color=col)
    box(c, 5.0, 5.0, 8.4, 6.6, SLIP, tint(SLIP, 0.92), 0.9)
    say(c, 6.7, 6.15, ["what the world said:", bold("``Dean's derivatives''")], color=SLIP, lead=0.5)
