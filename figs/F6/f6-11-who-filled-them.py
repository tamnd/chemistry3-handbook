"""F6, Chapter 11, fig:irb-who-filled. The empty places, the years in which they were filled, and the people."""

from _f6_11 import FULL, GREY, INK, SLIP, SOURCE, bold, figure, page, rect, say, when

FILLED = ((1923, 72, ("Coster", "Hevesy"), 3.45), (1925, 75, ("Tacke, Noddack", "Berg"), 1.1), (1937, 43, ("Perrier", "Segrè"), 3.45), (1939, 87, ("Perey",), 1.1),
          (1940, 85, ("Corson, Mackenzie", "Segrè"), 5.1), (1945, 61, ("Marinsky, Glendenin", "Coryell"), 3.45))


@figure("f6-11-who-filled-them", size=(FULL, 2.3), aspect="auto", kind="story",
        alt="A line of years from 1914 to 1948. Squares with numbers stand over and under it: 72 in 1923, Coster and Hevesy; 75 in 1925, Tacke, Noddack and Berg; 43 in 1937, Perrier and Segrè; 87 in 1939, Perey; 85 about 1940, Corson, Mackenzie and Segrè; "
            "61 in 1945, Marinsky, Glendenin and Coryell. The year 1914 is marked as the year of the list.")
def filled(c):
    page(c, FULL, 2.3)
    x = lambda y: 0.9 + (y - 1914) * 11.9 / 34
    c.path([(0.5, 2.35), (13.3, 2.35)], color=INK, width=1.4, arrow="->")
    for y in (1914, 1920, 1930, 1940):
        c.segment((x(y), 2.25), (x(y), 2.45), color=INK, width=1.0)
        say(c, x(y) + (0.02 if y != 1940 else 0.35), 2.02, str(y), color=GREY)
    say(c, x(1914) - 0.7, 3.4, ["the list", "of 1914"], pos="right", color=GREY)
    c.segment((x(1914), 2.4), (x(1914), 2.75), color=GREY, width=0.8)
    for year, n, people, y in FILLED:
        up = y > 2.4
        c.segment((x(year), 2.35), (x(year), y - 0.38 if up else y + 0.38), color=SOURCE, width=0.9)
        c.circle((x(year), 2.35), 0.08, n=24, color=SOURCE, fill=SOURCE)
        rect(c, x(year) - 0.36, y - 0.36, x(year) + 0.36, y + 0.36, SOURCE, "white", 1.4)
        say(c, x(year), y, bold(str(n)), color=SOURCE)
        words = [bold(("about " if n == 85 else "") + str(year)), ", ".join(people)] if n in (85, 87) else [bold(str(year)), *people]
        if n in (72, 61):
            say(c, x(year) + 0.48, y + 0.32, words, pos="right", lead=0.4)
        elif n == 43:
            say(c, x(year) - 0.48, y + 0.32, words, pos="left", lead=0.4)
        else:
            say(c, x(year) + 0.48, y + 0.22, words, pos="right")
