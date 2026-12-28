"""P8, Chapter 11, fig:dlv-history. Four people, two countries and three years"""

from _p8_11 import BACK, BLUE, GRAIN, RED, dot, page, tint, words

from chb.figlib import figure


@figure("p8-11-history-1941-1948", size=(5.3, 2.2), kind="story",
     alt="A line of years from 1939 to 1949. The years of the war are shaded. Above the line stand Derjaguin and Landau in Moscow at 1941. Below the line stand Verwey and Overbeek in the Netherlands, with papers in 1946 and a book in 1948.")
def history_1941_1948(c):
    page(c, 5.3, 2.2)
    X = lambda y: 1.0 + 1.14 * (y - 1939)
    c.polygon([(X(1939.67), 2.45), (X(1945.67), 2.45), (X(1945.67), 3.05), (X(1939.67), 3.05)], fill=tint(GRAIN, 0.75), color=None, width=0, layer=BACK)
    c.segment((X(1939), 2.75), (X(1949.6), 2.75), width=1.4)
    for y in range(1939, 1950):
        c.segment((X(y), 2.65), (X(y), 2.85), width=1.0)
    for y in (1939, 1949):
        words(c, X(y), 2.4, f"{y}", size="small", colour="mutedtext")
    words(c, X(1943.6), 3.25, "the war", size="small", colour="mutedtext")
    for y, d, k in ((1941.5, 0.9, RED), (1946.5, -0.5, BLUE), (1948.5, -0.5, BLUE)):
        c.segment((X(y), 2.75), (X(y), 2.75 + d), color=k, width=1.4)
        dot(c, (X(y), 2.75), "dot" if k == RED else "square", k, 0.11)
    words(c, X(1941.5), 4.55, ["1941, Moscow", "Boris Derjaguin and Lev Landau", "one paper"], colour=RED, line=0.42)
    words(c, X(1946.5), 1.75, ["1946", "papers"], colour=BLUE, line=0.42)
    words(c, X(1948.5), 1.75, ["1948", "a book"], colour=BLUE, line=0.42)
    words(c, X(1947.5), 0.72, ["Evert Verwey and Theo Overbeek", "the Netherlands"], colour=BLUE, line=0.42)
