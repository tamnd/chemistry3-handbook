"""F6, Chapter 6, fig:atw-third-gas. Three gases of carbon and oxygen: the oxygen for 100 parts of carbon. The third one is invented."""

from _f6_06 import ATOM, GREY, INK, SLIP, SOURCE, box, figure, page, say, tint


GASES = (("the third gas, invented", 88.8, SLIP), ("carbonic oxide", 133.2, SOURCE), ("carbonic acid", 266.4, SOURCE))
assert [round(v / 44.4, 6) for _, v, _ in GASES] == [2, 3, 6]


@figure("f6-06-problem-third-gas", size=(4.77, 1.85), aspect="auto", kind="graph",
        alt="Three pairs of bars. For 100 parts of carbon there are 88.8 parts of oxygen in the third gas, which is invented, 133.2 "
            "in carbonic oxide and 266.4 in carbonic acid.")
def problem_third_gas(c):
    page(c, 4.77, 1.85)
    X = lambda v: 4.1 + 0.0211 * v
    for k, (name, v, ink) in enumerate(GASES):
        y = 3.55 - 1.2 * k
        say(c, 3.9, y, name, pos="left", color=ink if ink == SLIP else INK)
        box(c, X(0), y - 0.3, X(100), y + 0.3, tint(ATOM["C"], 0.6), ATOM["C"], 0.9)
        say(c, X(50), y, "carbon 100")
        box(c, X(100), y - 0.3, X(100 + v), y + 0.3, tint(ATOM["O"], 0.65), ATOM["O"], 0.9)
        say(c, X(100 + v / 2), y, f"{v}" if v < 120 else f"oxygen {v}")
    say(c, X(183), 4.35, "parts by weight", color=GREY)
    say(c, X(100), 0.4, "each bar begins at the same 100 parts of carbon", color=GREY)
