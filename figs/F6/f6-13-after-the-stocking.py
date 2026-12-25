"""F6, Chapter 13, fig:nmt-after. Where the thread went, 1940 to 1946."""

from _f6_13 import FULL, GREY, MARK, SLIP, SOURCE, bold, dot, figure, page, rect, say, tint, when


@figure("f6-13-after-the-stocking", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A line of time from 1940 to 1946. In 1940 nine tenths of a bar are stockings. From November 1941 the thread goes to the army. In 1942 nearly the whole bar is parachutes and cords for tyres. In June 1946 in Pittsburgh "
            "40,000 people stand in line for 13,000 pairs, drawn as forty dots and thirteen dots.")
def after(c):
    page(c, FULL, 2.6)
    at = when(c, 0.5, 12.9, 0.75, 1940, 1947, range(1940, 1947))
    base, high = 1.6, 3.2
    for year, share, top in ((1940.5, 0.9, "1940"), (1942.5, 0.03, "1942")):
        x = at(year)
        rect(c, x - 0.55, base, x + 0.55, base + high * share, MARK, tint(MARK, 0.6), 0.9)
        rect(c, x - 0.55, base + high * share, x + 0.55, base + high, SLIP, tint(SLIP, 0.6), 0.9)
        say(c, x, base - 0.3, top, color=GREY)
    say(c, at(1940.5) + 0.7, base + 1.6, ["nine", "tenths:", "stockings"], pos="right", color=MARK)
    say(c, at(1942.5) + 0.7, base + 1.6, ["nearly all:", "parachutes and", "cords for tyres"], pos="right", color=SLIP)
    x = at(1941 + 10 / 12)
    c.segment((x, 0.75), (x, 5.5), color=GREY, width=0.9, dash="dashed")
    say(c, x, 6.15, ["from November 1941", "to the army"], color=GREY)
    x = at(1946 + 5.5 / 12)
    dot(c, x, 0.75, "source", 0.11)
    say(c, 11.1, 6.15, [bold("Pittsburgh, June 1946"), "one dot is 1000 people or pairs"], color=GREY)
    for n, y, words, col in ((40, 5.1, "40,000 people", GREY), (13, 2.7, "13,000 pairs", MARK)):
        for i in range(n):
            c.circle((9.75 + 0.27 * (i % 10), y - 0.27 * (i // 10)), 0.095, n=16, color=col, fill=tint(col, 0.4), width=0.6)
        say(c, 9.65, y - 0.27 * ((n - 1) // 10) - 0.45, words, pos="right", color=SOURCE)
