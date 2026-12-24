"""F6, Chapter 4, fig:phg-error. The idea of a balance, a look and oxygen, and under it the years of the balance and the year of the name."""

from _f6_04 import FULL, INK, SLIP, SOURCE, TODAY, card, dot, figure, page, say, when


@figure("f6-04-error-oxygen-was-obvious", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Above: an orange card with the words: a balance, one look, oxygen. Under it a line of time from 1600 to 1800. Points "
            "on it, each with a gain on a balance: Brun 1630, Boyle 1673, Lomonosov 1756, Guyton 1772, Lavoisier 1774. A square at "
            "1777: somebody can say what came in. A bow over 147 years connects 1630 and 1777.")
def error_oxygen_was_obvious(c):
    page(c, FULL, 2.7)
    card(c, 2.6, 5.75, 10.9, 6.7, SLIP, k=0.85, width=1.4)
    say(c, 6.75, 6.22, "one balance, one look, and there is oxygen", size="normalsize")
    at = when(c, 0.7, 12.9, 1.85, 1620, 1800, ticks=range(1620, 1801, 20))
    for year, name, y in ((1630, "Brun", 2.55), (1673, "Boyle", 2.55), (1756, "Lomonosov", 2.55), (1772, "Guyton", 3.05), (1774, "Lavoisier", 3.55)):
        dot(c, at(year), 1.85, r=0.11)
        if y > 2.6:
            c.segment((at(year), 1.98), (at(year), y - 0.22), color=SOURCE, width=0.7)
        say(c, at(year) + (0 if year < 1770 else 0.05), y, name, color=SOURCE, pos="center" if year < 1770 else "left")
    x = at(1777)
    c.segment((x, 1.98), (x, 4.0), color=TODAY, width=1.4)
    dot(c, x, 1.85, "today", r=0.13)
    say(c, x + 0.15, 3.95, ["1777:", "what", "came in"], pos="right", color=TODAY, lead=0.42)
    c.path([(at(1630), 3.0), (at(1630), 4.6), (x, 4.6), (x, 4.15)], color=INK, width=1.0)
    say(c, (at(1630) + x) / 2, 4.95, f"{1777 - 1630} years", size="normalsize")
    say(c, 0.7, 0.75, "each point: somebody had the gain on a balance", pos="right", color=SOURCE)
