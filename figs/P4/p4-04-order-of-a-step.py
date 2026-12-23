"""P4, Chapter 4, fig:ste-order-of-a-step. The event, its law, and the rate when one concentration is doubled."""

from _p4_04 import FORMED, FORWARD, FULL, USED, ce, page, pl, tint

from chb.figlib import figure

ROWS = ((0.0, "A -> P", r"r = k\,[\mathrm{A}]", 1), (4.55, "A + B -> P", r"r = k\,[\mathrm{A}][\mathrm{B}]", 1),
        (9.1, "2A -> P", r"r = k\,[\mathrm{A}]^2", 2))


def ball(c, x, y, letter, color):
    c.circle((x, y), 0.25, n=36, width=0.8, color=color, fill=tint(color, 0.7))
    c.label((x, y), rf"\mathrm{{{letter}}}", pos="center")


@figure("p4-04-order-of-a-step", size=(FULL, 2.7), kind="graph",
        alt="Three columns. One A, the rate against the concentration of A is a straight line, and twice the A gives twice the rate. One A and "
            "one B, again a straight line, twice. Two A, the curve bends up, and twice the A gives four times the rate.")
def orders(c):
    page(c, FULL, 2.7)
    for i, (x, line, law, n) in enumerate(ROWS):
        c.rounded_rect(x + 0.35, 5.35, x + 4.15, 6.65, 0.12, color=FORWARD, width=0.9, fill=tint(FORWARD, 0.96))
        c.label((x + 2.7, 6.0), ce(line), pos="center")
        ball(c, x + 0.8, 6.0, "A", USED)
        if i:
            ball(c, x + 1.36, 6.0, "B" if i == 1 else "A", FORMED if i == 1 else USED)
        c.label((x + 2.25, 4.75), law, pos="center", color=FORWARD)
        f = pl.Frame(c, (0, 2.3), (0, 4.4), box=(x + 0.8, 0.75, x + 3.35, 3.9))
        f.axes(r"[\mathrm{A}]", "r", "", "", xticks=(1, 2), yticks=(1, 2, 4) if n == 2 else (1, 2), over=0.25)
        f.curve(lambda u, n=n: u ** n, 0, 2.07, color=FORWARD)
        for u in (1, 2):
            c.helper(f(u, 0), f(u, u ** n))
            c.helper(f(0, u ** n), f(u, u ** n))
            c.point(f(u, u ** n), color=FORWARD, r=2)
