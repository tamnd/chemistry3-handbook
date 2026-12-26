"""F6, Chapter 7, fig:krl-fifty-years. Prints that use equal numbers in equal volumes, from 1811 to 1860."""

from _f6_07 import FULL, GREY, SLIP, SOURCE, dot, figure, page, say, tint


# (name, year of the print, end of the dashed tail or None, words)
ROWS = (("Avogadro", 1811, None, "has the idea"), ("Berzelius", 1813, 1827, "keeps it for elements that are gases"), ("Ampere", 1814, None, "has it again, by another way"),
        ("Dumas", 1826, 1836, "weighs vapours, and stops"), ("Gaudin", 1833, None, "molecules of 1, 2 or more atoms"),
        ("Gerhardt", 1843, 1851, "new formulas"), ("Cannizzaro", 1858, None, "the table"))


@figure("f6-07-fifty-years", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A line of time from 1810 to 1860 with seven rows. Avogadro 1811, has the idea. Berzelius 1813, keeps it for elements that "
            "are gases, dashed tail. Ampère 1814, has it again. Dumas 1826, weighs vapours and stops, dashed tail. Gaudin 1833, lets "
            "molecules have 1, 2 or more atoms. Gerhardt 1843, new formulas, dashed tail to 1851. Cannizzaro 1858, the table. A "
            "line marks the congress in 1860.")
def fifty_years(c):
    page(c, FULL, 2.7)
    X = lambda t: 2.3 + 0.2 * (t - 1810)
    for t in range(1810, 1861, 10):
        c.segment((X(t), 0.8), (X(t), 6.35), color=tint(GREY, 0.72), width=0.5)
        say(c, X(t), 0.42, str(t), color=GREY)
    c.segment((X(1860), 0.8), (X(1860), 6.35), color=GREY, width=1.8)
    say(c, 13.3, 6.62, "the congress", pos="left", color=GREY)
    for k, (name, t, end, words) in enumerate(ROWS):
        y = 5.95 - 0.78 * k
        say(c, 2.1, y, name.replace("Ampere", "Amp\\`ere"), pos="left", size="normalsize")
        if end:
            c.segment((X(t), y), (X(end), y), color=SLIP, width=1.8, dash="dashed")
        dot(c, X(t), y, r=0.12)
        say(c, X(t), y + 0.33, str(t), color=SOURCE)
        if name in ("Cannizzaro", "Gerhardt"):
            say(c, X(t) - 0.3, y, words, pos="left")
        else:
            say(c, X(end or t) + 0.25, y, words, pos="right")
