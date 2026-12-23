"""P3, Chapter 4, fig:one-steam-in-numbers. The two paths of the steam as an account."""

from _p3_04 import BIG, COLD, ENTROPY, GREY, HEAT, STOCK, page, say, signed, tint

from chb.figlib import BACK, FULL, figure

H = 2.6
ROWS = (("A", "warm at 1 bar", 2139, 4.834), ("A", "press at 200 °C", -2794, -5.905), ("B", "press at 140 °C", -2502, -6.056), ("B", "warm at 2 bar", 2205, 4.984))
SUMS = {p: (sum(r[2] for r in ROWS if r[0] == p), sum(r[3] for r in ROWS if r[0] == p)) for p in "AB"}
BOOK = 135.26 - 136.33
assert SUMS["A"][0] == -655 and SUMS["B"][0] == -297 and {round(v[1], 2) for v in SUMS.values()} == {round(BOOK, 2)} == {-1.07}


@figure("p3-04-steam-in-numbers", size=(FULL, H), kind="drawing",
        alt="A table. Path A: warm at 1 bar 2139 joules and 4.834 joules per kelvin, press at 200 degrees minus 2794 and minus 5.905, sum minus 655 joules and minus 1.07. Path B: "
            "press at 140 degrees minus 2502 and minus 6.056, warm at 2 bar 2205 and 4.984, sum minus 297 joules and minus 1.07. The steam table prints minus 1.07.")
def numbers(c):
    page(c, FULL, H)
    cq, cs, y = 9.2, 13.0, 6.25
    say(c, 0.2, y, "path", "mutedtext", "right", gap=0)
    say(c, 1.6, y, "leg", "mutedtext", "right", gap=0)
    say(c, cq, y, "heat, J", HEAT, "left", gap=0)
    say(c, cs, y, "entropy, J/K", ENTROPY, "left", gap=0)
    c.segment((0, y - 0.38), (BIG, y - 0.38), color=STOCK, width=0.9)
    y -= 0.78
    for p, col in (("A", HEAT), ("B", COLD)):
        for k, (_, leg, q, s) in enumerate(r for r in ROWS if r[0] == p):
            if not k:
                say(c, 0.2, y, p, col, "right", gap=0, size="normalsize")
            say(c, 1.6, y, leg, pos="right", gap=0)
            say(c, cq, y, f"${signed(q, 0)}$", pos="left", gap=0)
            say(c, cs, y, f"${signed(s, 3)}$", pos="left", gap=0)
            y -= 0.6
        c.polygon([(1.4, y - 0.29), (BIG, y - 0.29), (BIG, y + 0.29), (1.4, y + 0.29)], fill=tint(col, 0.88), color=None, layer=BACK)
        say(c, 1.6, y, "sum", pos="right", gap=0)
        say(c, cq, y, f"${signed(SUMS[p][0], 0)}$", HEAT, "left", gap=0)
        say(c, cs, y, f"${signed(SUMS[p][1], 2)}$", ENTROPY, "left", gap=0, size="normalsize")
        y -= 0.45
        c.segment((0, y), (BIG, y), color=GREY, width=0.4)
        y -= 0.42
    say(c, 0.2, y - 0.05, "the entropy that the steam table prints", pos="right", gap=0)
    say(c, cs, y - 0.05, f"${signed(BOOK, 2)}$", ENTROPY, "left", gap=0, size="normalsize")
