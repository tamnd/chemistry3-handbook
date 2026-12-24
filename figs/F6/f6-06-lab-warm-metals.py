"""F6, Chapter 6, fig:atw-lab-metals. Ten products of heat and weight before anything is changed, with bands at 6, 12, 18 and 24."""

from _f6_06 import FULL, GREY, SOURCE, box, dot, figure, page, say, tint


LIST = (("sulfur", 0.1880, 32.2), ("iron", 0.1100, 111), ("cobalt", 0.1498, 117), ("nickel", 0.1035, 117), ("copper", 0.0949, 129), ("zinc", 0.0927, 129),
        ("silver", 0.0557, 430), ("tellurium", 0.0912, 129), ("gold", 0.0298, 397), ("lead", 0.0293, 416))
assert [round(h * a, 1) for _, h, a in LIST] == [6.1, 12.2, 17.5, 12.1, 12.2, 12.0, 24.0, 11.8, 11.8, 12.2]


@figure("f6-06-lab-warm-metals", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="Ten rows over a scale from 0 to 27. A blue band stands at 6.0, three grey bands at 12, 18 and 24. Sulfur has its dot "
            "in the blue band. Iron, nickel, copper, zinc, tellurium, gold and lead have theirs in the band at 12, cobalt just "
            "before 18 and silver at 24.")
def lab_warm_metals(c):
    page(c, FULL, 2.85)
    X = lambda v: 2.2 + 0.405 * v
    for n in (1, 2, 3, 4):
        box(c, X(6 * n * 0.97), 1.1, X(6 * n * 1.03), 6.55, tint(SOURCE if n == 1 else GREY, 0.7), None)
        say(c, X(6 * n), 6.85, "6.0" if n == 1 else f"{n} times", color=SOURCE if n == 1 else GREY)
    for v in range(0, 28, 6):
        c.segment((X(v), 1.02), (X(v), 1.1), color=GREY, width=1.0)
        say(c, X(v), 0.75, str(v), color=GREY)
    c.path([(X(0), 6.55), (X(0), 1.1), (X(27), 1.1)], color=GREY, width=1.1)
    for k, (name, h, a) in enumerate(LIST):
        y = 6.2 - 0.53 * k
        c.segment((X(0), y), (X(h * a), y), color=tint(GREY, 0.5), width=0.6, dash="dotted")
        say(c, X(0) - 0.15, y, name, pos="left")
        dot(c, X(h * a), y, r=0.12)
    say(c, X(13.5), 0.28, "specific heat times weight of 1814", color=GREY)
