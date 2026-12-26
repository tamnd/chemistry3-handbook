"""F6, Chapter 10, fig:dye-trained. Chemists in German and in British works by training, as printed in Dewar's address of 1902; a square is ten people."""

from _f6_10 import FULL, GREY, SOFT, SOURCE, bold, figure, page, rect, say, tint

GROUPS = (("633 chemists in German works", 633, 532), ("500 chemists in British works", 500, 155))
S = 0.42


@figure("f6-10-trained-in-numbers", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Two fields of squares, one square for ten chemists. German works: 63 squares, 53 of them blue, with a full training, 84 percent. British works: 50 squares, 16 of them blue, 31 percent.")
def trained(c):
    page(c, FULL, 2.3)
    for k, (name, n, full) in enumerate(GROUPS):
        x0 = 0.3 + 7.0 * k
        say(c, x0, 5.45, bold(name), pos="right", size="small")
        for i in range(round(n / 10)):
            blue = i < int(full / 10 + 0.5)
            x, y = x0 + (S + 0.06) * (i % 12), 4.65 - (S + 0.06) * (i // 12)
            rect(c, x, y - S / 2, x + S, y + S / 2, SOURCE if blue else GREY, tint(SOURCE, 0.35) if blue else "white", 0.9)
        say(c, x0, 1.35, f"{full} with a full training: {100 * full / n:.0f} percent", pos="right", color=SOURCE)
    c.segment((6.75, 1.1), (6.75, 5.6), color=SOFT, width=1.0)
    rect(c, 0.3, 0.3, 0.6, 0.6, SOURCE, tint(SOURCE, 0.35), 0.9)
    say(c, 0.75, 0.45, "ten with a degree or the diploma of a technical school", pos="right", color=GREY)
    rect(c, 9.2, 0.3, 9.5, 0.6, GREY, "white", 0.9)
    say(c, 9.65, 0.45, "ten without", pos="right", color=GREY)
