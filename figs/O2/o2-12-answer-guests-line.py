"""O2, Chapter 12, fig:amn-answer-guests. The line of the eight guests with the two that were not used to draw it."""

from _o2_12 import GUESTS, OUT, WRONG, guest_line, line, page, span, words

from chb.figlib import FULL, figure

H = 2.9


@figure("o2-12-answer-guests-line", size=(FULL, H), aspect="auto", kind="graph",
        alt="The eight points and the line of the lab, and two rings for the guests that were not used. The second NH2 at 4.87 has 6.16, a little below the line. The nitro group across the ring at 3.43 has 1.02, "
            "far below the line, with an arrow for the distance of 1.3.")
def answer(c):
    page(c, FULL, H)
    at = guest_line(c)
    slope, zero = line()
    for g, name, colour, dx, dy in (("NH2", r"$\mathrm{NH_2}$: 6.16", OUT, 0.35, -0.42), ("NO2", r"$\mathrm{NO_2}$: 1.02", WRONG, 1.1, 0.0)):
        p = GUESTS[g, "across"]
        a, b = p["benzoic acid"], p["aniline"]
        x, y = at(a, b)
        c.circle((x, y), 0.14, n=40, color=colour, width=1.6, fill="white")
        words(c, x + dx, y + dy, name, colour)
        if g == "NO2":
            span(c, x, y + 0.17, at(a, zero + slope * a)[1] - 0.04, colour)
            words(c, x + 0.15, y + 0.5, f"{zero + slope * a - b:.1f}", colour, pos="right")
