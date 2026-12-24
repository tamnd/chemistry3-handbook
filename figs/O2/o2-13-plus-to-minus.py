"""O2, Chapter 13, fig:sug-plus-to-minus. The turn of light, for each gram of sucrose at the start, against the part that is cut."""

from _o2_13 import ALPHA, BETA, CENTRE, Frame, page, say

from chb.figlib import FULL, figure

H = 2.5
START, END = 66.5, -20.0


@figure("o2-13-plus-to-minus", size=(FULL, H), aspect="auto", kind="graph",
        alt="A straight line on a graph of the turn of light against the part of the sucrose that is cut, in percent. It starts at +66.5 and ends at -20. It crosses zero at 77 percent.")
def cut(c):
    page(c, FULL, H)
    f = Frame(c, (1.2, 1.05, 12.9, 5.7), (0, 100), (-40, 80), range(0, 101, 25), range(-40, 81, 20), r"cut, in \%", "turn of light, per gram of sucrose at the start")
    c.segment(f(0, 0), f(100, 0), color="ink", width=1.3)
    c.segment(f(0, START), f(100, END), color=ALPHA, width=1.8)
    zero = 100 * START / (START - END)
    c.circle(f(zero, 0), 0.12, color=CENTRE, width=1.2, fill="white")
    say(c, *f(zero + 2, 11), "no turn at all", CENTRE, "right")
    say(c, *f(4, 71), "sucrose, +66.5", ALPHA, "right")
    say(c, *f(98, -28), "glucose and fructose, about $-$20", BETA, "left")
