"""B2, Chapter 11, fig:mtc-three-pockets. The head in three moments, each a third of a turn on."""

from _b2_11 import BODY, GIBBS, PHOSPHATE, atp, bend, head, np, page, round_arrow, say, tint
from chb.figlib import FULL, figure

H = 2.9


@figure("b2-11-three-pockets", size=(FULL, H), kind="drawing",
        alt="Three round heads side by side, seen from above, each with three pockets A, B and C and a green shaft in the middle. In the first the "
            "shaft leans on A, which is open; C is tight and holds ATP, and B is loose and holds ADP with phosphate. In the second the shaft leans "
            "on C, which is open; B is tight and A is loose. In the third it leans on B; A is tight and C is loose.")
def draw(c):
    page(c, FULL, H)
    for k, (x, t) in enumerate(((2.3, "start"), (6.8, "a third on"), (11.3, "two thirds on"))):
        open_, tight, loose = head(c, x, 4.0, 1.85, 90 - 120 * k)
        say(c, x, 6.95, r"\textbf{" + t + "}")
        round_arrow(c, x, 4.0, 0.92, 70 - 120 * k, 0 - 120 * k, width=1.8)
        if k:
            u = open_ - np.array([x, 4.0])
            u /= np.linalg.norm(u)
            q = np.array([x, 4.0]) + 2.05 * u + np.array([0.0, -0.75])
            bend(c, tuple(open_), tuple(q + np.array([0.0, 0.32])), 0.18 * (3 - 2 * k), GIBBS, 1.8)
            atp(c, q[0], q[1], 0.25, "")
    for x, state, t in ((1.3, "white", "open: lets go"), (5.3, tint(PHOSPHATE, 0.88), "loose: ADP and phosphate"), (10.4, tint(PHOSPHATE, 0.62), "tight: ATP")):
        c.circle((x, 0.6), 0.2, fill=state, color=BODY if state == "white" else PHOSPHATE, width=1.2)
        say(c, x + 0.35, 0.6, t, "right")
