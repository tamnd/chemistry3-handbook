"""O3, Chapter 9, fig:cuh-check-false-conclusion. A spectrum, a flask and four sentences."""

from _o3_09 import A_INK, B_INK, GREY, PB, flask, model, np, page, peaks, say, shape, shares, tint

from chb.figlib import FULL, figure


@figure("o3-09-check-false-conclusion", size=(FULL, 2.5), kind="drawing",
        alt="On the left a spectrum with a signal of 91 percent for A and one of 9 percent for B, and a flask with 90 percent of P B. On "
            "the right four sentences. 1: Nine of ten molecules have shape A now. 2: A is the shape that reacts, because we see it. 3: "
            "There must be a hidden third shape. 4: The shares by themselves do not foretell the products here.")
def views(c):
    page(c, FULL, 2.5)
    line = peaks(((1.2, 91), (3.0, 9)), 0.05)
    c.path([(0.3 + x, 3.9 + 2.0 * line(x) / line(1.2)) for x in np.linspace(0, 4.2, 500)], color="ink", width=1.1)
    c.segment((0.3, 3.85), (4.5, 3.85), color=GREY, width=0.7)
    say(c, 1.85, 5.5, "91 \\% A", pos="right", color=A_INK)
    say(c, 3.3, 4.5, "9 \\% B", color=B_INK)
    flask(c, 1.4, 0.7, 2.3, colour=B_INK)
    say(c, 2.75, 1.6, "90 \\% " + PB, pos="right", color=B_INK)
    for k, lines in enumerate((("Nine of ten molecules have shape A now.",), ("A is the shape that reacts,", "because we see it."), ("There must be a hidden third shape.",),
                               ("The shares by themselves do not", "foretell the products here."))):
        y = 5.35 - 1.35 * k
        c.rounded_rect(5.5, y - 0.6, 13.3, y + 0.6, 0.12, color=GREY, width=0.8, fill=tint(GREY, 0.93))
        say(c, 5.8, y, r"\textbf{" + str(k + 1) + "}", pos="right")
        for i, t in enumerate(lines):
            say(c, 6.35, y + (0.22 if len(lines) == 2 else 0) - 0.44 * i, t, pos="right")
    model(c, 13.3, 0.3)
