"""F7, Chapter 14, fig:flx-four. The 24 exchanges of four things in classes, beside the classes of the moves of methane."""

from _f7_14 import HEAD, IMPROPER, MIRROR, TURN, axis, group, model, move, page, plane, polar

from chb.figlib import FULL, figure

CORNER = [(1, 1, 1), (-1, -1, 1), (-1, 1, -1), (1, -1, -1)]
CASES = (("E", 1, (), "E"), ("(123)", 8, ((1, 2, 3),), "C3"), ("(12)(34)", 3, ((1, 2), (3, 4)), "C2"), ("(1234)", 6, ((1, 2, 3, 4),), "S4"), ("(12)", 6, ((1, 2),), "sd"))


@figure("f7-14-orders-of-four", size=(FULL, 3.6), kind="drawing",
        alt="Five columns with the numbers 1, 8, 3, 6 and 6. In the upper row four numbered dots with arrows show no ring, a ring of three, two rings of two, a ring of four and one ring of two. In the lower row a molecule of methane with the same numbers shows the move that does it: nothing, a turn by 120 degrees, a half turn, a turn by 90 degrees with a mirror, and a mirror.")
def four(c):
    page(c, FULL, 3.6)
    head = {n: k for k, n in HEAD["Td"]}
    for i, (name, many, rings, kind) in enumerate(CASES):
        assert head[kind] == many
        x = 1.5 + 2.62 * i
        color = {"E": "ink", "S4": IMPROPER, "sd": MIRROR}.get(kind, TURN)
        dots = [polar(0.85, a, (x, 7.35)) for a in (135, 225, 315, 45)]
        for ringed in rings:
            for k, n in enumerate(ringed):
                p, q = dots[n - 1], dots[ringed[(k + 1) % len(ringed)] - 1]
                far = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
                d, side = ((q[0] - p[0]) / far, (q[1] - p[1]) / far), 0.1 if len(ringed) == 2 else 0
                c.arrow((p[0] + 0.27 * d[0] - side * d[1], p[1] + 0.27 * d[1] + side * d[0]), (q[0] - 0.27 * d[0] - side * d[1], q[1] - 0.27 * d[1] + side * d[0]), color=color, width=1.5)
        for n, p in enumerate(dots, 1):
            c.circle(p, 0.22, fill="white", color="ink", width=0.9)
            c.text(p, str(n), size="small")
        c.text((x, 5.85), name, color=color)
        c.text((x, 5.15), f"{many} of them" if many > 1 else "1", size="small")
        v = (24, 14, 0.62, (x, 2.75))
        more = {"C3": lambda v=v: axis(c, (1, 1, -1), 3, *v, half=2.2), "C2": lambda v=v: axis(c, (0, 1, 0), 2, *v, half=2.0),
                "S4": lambda v=v: axis(c, (1, 0, 0), 4, *v, half=1.7, improper=True), "sd": lambda v=v: plane(c, (1, 0, 1), *v, half=1.6)}.get(kind, list)()
        model(c, v, [(0, 0, 0), *CORNER], [(0, k) for k in range(1, 5)], ("", 1, 2, 3, 4), ("", *("white",) * 4), 0.22, "C", more=more)
        c.label((x, 0.55), move(kind, many), pos="center", color=color)
    c.label((0.3, 0.55), group("Td"), pos="center", size="small")
