"""O3, Chapter 7, fig:ham-summary. The three things in a plot, the question of each one, and what each one leaves open."""

import numpy as np
from _o3_07 import CENTRE, FULL, GREY, META, PARA, POOR, RATE_NAME, RICH, SIGMA_NAME, card, figure, page, say


@figure("o3-07-summary-sign-size-shape", size=(FULL, 3.1), aspect="auto", kind="map",
        alt="Three cards. Sign: a rising and a falling line, the question whether the place gets richer or poorer, and still open is by how much. "
            "Size: a steep and a flat line, the question how much charge and how near, and still open is which of the two. Shape: a valley and a "
            "hill, the question whether there is one story or two, and still open is which mechanism.")
def summary(c):
    page(c, FULL, 3.1)
    cards = (("Sign", ("Does the place get", "richer or poorer?"), ("by how much"), META),
             ("Size", ("How much charge,", "and how near?"), ("which of the two"), CENTRE),
             ("Shape", ("One story", "or two?"), ("the names of the steps"), PARA))
    for k, (title, asks, left, colour) in enumerate(cards):
        x = 0.15 + 4.45 * k
        card(c, x, 0.2, x + 4.25, 7.3, colour)
        say(c, x + 2.12, 6.95, r"\textbf{" + title + "}", colour)
        a, b, e, g = x + 0.6, 3.65, x + 3.75, 6.2
        c.arrow((a, b), (a, g + 0.2), color=GREY, width=0.8)
        c.arrow((a, b), (e + 0.2, b), color=GREY, width=0.8)
        say(c, a + 0.12, g + 0.12, RATE_NAME, "mutedtext", "right")
        say(c, e + 0.1, b - 0.28, SIGMA_NAME, "mutedtext")
        at = lambda u, v, a=a, b=b, e=e, g=g: (a + 0.2 + (e - a - 0.3) * u, b + 0.15 + (g - b - 0.7) * v)
        if k == 0:
            c.segment(at(0, 0), at(1, 1), color=RICH, width=1.6)
            c.segment(at(0, 1), at(1, 0), color=POOR, width=1.6)
            say(c, at(1, 1)[0], at(1, 1)[1] + 0.25, "$+$", RICH)
            say(c, at(1, 0)[0], at(1, 0)[1] + 0.3, "$-$", POOR)
        elif k == 1:
            c.segment(at(0, 0), at(1, 1), color=colour, width=1.6)
            c.segment(at(0, 0), at(1, 0.22), color=colour, width=1.6)
        else:
            us = np.linspace(0, 1, 40)
            c.path([at(u, 0.52 + 1.9 * (u - 0.5) ** 2) for u in us], color=colour, width=1.6)
            c.path([at(u, 0.40 - 1.6 * (u - 0.5) ** 2) for u in us], color=colour, width=1.6, dash="dashed")
        say(c, x + 2.12, 2.75, asks[0])
        say(c, x + 2.12, 2.3, asks[1])
        c.segment((x + 0.4, 1.85), (x + 3.85, 1.85), color=colour, width=0.5)
        say(c, x + 2.12, 1.4, "still open", "mutedtext")
        say(c, x + 2.12, 0.9, left)
