"""A1, Chapter 11, fig:cal-check-which-way. Three samples and what is known about them."""

from _a1_11 import ANALYTE, STRUT, page

from chb.figlib import FULL, figure

CARDS = (("mineral water", ("forty bottles", "one known addition:", "99 percent found")), ("one fish sauce", ("one bottle", "one known addition:", "70 percent found", "no such sauce without", "the substance")),
         ("blood on paper", ("cut out, washed out,", "filtered and dried", "each time another", "share is lost")))


@figure("a1-11-check-which-way", size=(FULL, 1.85), aspect="auto", kind="drawing",
        alt="Three cards. Mineral water: forty bottles; one known addition, 99 percent found. One fish sauce: one bottle; one known addition, 70 percent found; there is no such sauce without the substance. Blood on paper: cut out, "
            "washed out, filtered and dried; each time another share is lost.")
def cards(c):
    page(c, FULL, 1.85)
    for k, (head, lines) in enumerate(CARDS):
        x = 2.25 + 4.48 * k
        c.rounded_rect(x - 2.1, 0.15, x + 2.1, 4.5, 0.15, color=ANALYTE, width=1.0, fill="#F8FAFF")
        c.text((x, 4.0), STRUT + rf"\textbf{{{k + 1}}}\quad {head}", color=ANALYTE)
        c.segment((x - 1.9, 3.6), (x + 1.9, 3.6), color="light", width=0.8)
        for j, t in enumerate(lines):
            c.text((x, 3.1 - 0.58 * j), STRUT + t)
