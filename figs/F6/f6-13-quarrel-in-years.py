"""F6, Chapter 13, fig:nmt-quarrel. The quarrel on a line of time, 1918 to 1956."""

from _f6_13 import FULL, GREY, SOFT, SOURCE, bold, dot, figure, page, rect, say, tint, when

EVENTS = ((1920, 5.65, "1920", ["the paper:", "long chains,", "usual bonds"]), (1922, 1.75, "1922", ["rubber and", "hydrogen: changed,", "still large"]), (1926, 5.65, "1926", ["Düsseldorf:", "X-rays do not", "decide"]),
          (1930, 1.75, "1930", ["the thread of Hill,", "more than 12,000"]), (1935, 5.65, "1935", ["the fibre that", "becomes nylon"]), (1953, 5.65, "1953", ["the prize for", "Staudinger"]))


@figure("f6-13-quarrel-in-years", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A line of time from 1918 to 1956 with six blue dots. 1920 the paper on long molecules; 1922 rubber and hydrogen, still large; 1926 Düsseldorf, X-rays do not decide; 1930 the thread of Hill; 1935 the fibre that becomes nylon; "
            "1953 the prize. A pale bar over the 1930s says: now most chemists accept it.")
def quarrel(c):
    page(c, FULL, 2.6)
    base = 3.35
    at = when(c, 0.7, 12.8, base, 1918, 1956, (1920, 1930, 1940, 1950))
    rect(c, at(1930), base + 0.13, at(1940), base + 0.55, None, tint(SOURCE, 0.8), 0)
    say(c, at(1939), base - 0.95, "in the 1930s: generally accepted,", pos="right", color=SOURCE)
    say(c, at(1939), base - 1.37, "says the speech of 1953", pos="right", color=SOURCE)
    for year, y, name, words in EVENTS:
        up = y > base
        x = at(year)
        c.segment((x, base), (x, y - 1.05 if up else y + 0.3), color=SOFT, width=1.0)
        dot(c, x, base, "source", 0.12)
        left = max(0.05, x - (1.35 if year == 1922 else 0.85)) if year != 1953 else x - 1.6
        say(c, left, y + 0.45 if up else y, bold(name), pos="right", color=SOURCE)
        say(c, left, y + 0.03 if up else y - 0.42, words, pos="right", lead=0.4)
    say(c, 13.4, 0.2, "each event is told in this chapter with its source", pos="left", color=GREY)
