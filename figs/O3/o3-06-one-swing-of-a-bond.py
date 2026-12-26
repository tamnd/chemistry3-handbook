"""O3, Chapter 6: one swing of a bond."""

from _o3_06 import CENTRE, IN, OFTEN, OUT, PASS, RT, lines, math, page, words

from chb.figlib import FULL, figure


@figure("o3-06-one-swing-of-a-bond", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="A line of times on a scale of powers of ten, from a hundredth of a picosecond to a day. Below the line: one swing of a C-H bond, 11 "
            "femtoseconds, and the stay on a pass, 0.16 picoseconds. Above it: a tertiary cation, 1 to 7 picoseconds, and molecules behind "
            "walls of 22, 50 and 100 kilojoule per mole: 1.2 nanoseconds, 93 microseconds and 15 hours.")
def one_swing_of_a_bond(c):
    page(c, FULL, 2.3)
    x = lambda s: 1.0 + (math.log10(s) + 14.4) * 0.615
    c.arrow((0.3, 2.6), (13.3, 2.6), color="ink", width=0.9)
    for s, name in ((1e-12, "1 ps"), (1e-9, "1 ns"), (1e-6, "1 µs"), (1e-3, "1 ms"), (1, "1 s"), (3600, "1 h")):
        c.segment((x(s), 2.5), (x(s), 2.7), color="ink", width=0.9)
        words(c, x(s), 2.2, name, "mutedtext")
    stay = lambda g: 1 / (OFTEN * 298.15 * math.exp(-1e3 * g / RT))
    assert round(stay(22) * 1e9, 1) == 1.2 and round(stay(50) * 1e6) == 93 and round(stay(100) / 3600) == 15 and round(stay(0) * 1e12, 2) == 0.16
    for s, y, rows, colour, shift in ((11.5e-15, 1.35, ["one swing", "of C$-$H"], IN, -0.2), (0.16e-12, 0.75, ["the stay", "on a pass"], PASS, 0.75)):
        c.segment((x(s), 2.6), (x(s), y + 0.45 if shift < 0 else y), color=colour, width=0.9)
        c.circle((x(s), 2.6), 0.09, fill=colour, color=colour)
        lines(c, x(s) + shift + (0.12 if shift > 0 else 0), y, rows, colour)
    c.segment((x(1e-12), 2.6), (x(7e-12), 2.6), color=OUT, width=4.5)
    up = (x(2.6e-12), 3.05)
    c.segment((up[0], 2.6), up, color=OUT, width=0.9)
    lines(c, up[0] + 0.1, 3.5, ["a tertiary cation", "in its shallow valley"], OUT)
    for s, y, rows in ((stay(22), 4.75, ["wall of", "22 kJ/mol"]), (stay(50), 3.65, ["wall of", "50 kJ/mol"]), (stay(100), 3.65, ["wall of", "100 kJ/mol"])):
        c.segment((x(s), 2.6), (x(s), y - 0.45), color=CENTRE, width=0.9)
        c.circle((x(s), 2.6), 0.09, fill=CENTRE, color=CENTRE)
        lines(c, x(s), y, rows, CENTRE)
    words(c, 13.2, 5.4, "valleys: there is a wall, so cold helps", "mutedtext", "left")
    words(c, 13.2, 0.9, "no valley: cold does not help", "mutedtext", "left")
