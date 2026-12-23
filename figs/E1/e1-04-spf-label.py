"""E1, Chapter 4, fig:sun-label. An invented bottle and what each sign on it says."""

from _e1_04 import CREAM, TEAL, lines, page, quad, say, tint

from chb.figlib import FILL, FULL, figure


def jar(c, x, y, words):
    """The sign of the open jar, with a number of months in it."""
    c.rounded_rect(x - 0.62, y - 0.5, x + 0.62, y + 0.42, 0.1, color="ink", width=1.2, fill="white", layer=FILL)
    c.path([(x - 0.58, y + 0.58), (x - 0.5, y + 0.86), (x + 0.68, y + 0.7), (x + 0.6, y + 0.44)], closed=True, color="ink", width=1.1, fill="white", layer=FILL)
    say(c, x, y - 0.04, words)


@figure("e1-04-spf-label", size=(FULL, 3.1), kind="drawing",
        alt="An invented bottle with the words sun lotion, SPF 30, high protection, the letters UVA in a circle, an open jar with 12M, and a list with two filters. Lines lead to what each of them says.")
def bottle(c):
    page(c, FULL, 3.1)
    c.path([(2.6, 7.1), (4.4, 7.1), (4.4, 7.7), (2.6, 7.7)], closed=True, color=CREAM, width=0.9, fill=tint(CREAM, 0.5))
    c.rounded_rect(1.3, 0.2, 5.7, 7.1, 0.4, color=CREAM, width=1.4, fill="#FFF7E3", layer=FILL)
    say(c, 3.5, 6.6, r"\textbf{SUN LOTION}")
    say(c, 3.5, 5.75, r"\textbf{SPF 30}", size="large")
    say(c, 3.5, 5.15, "high protection")
    c.circle((4.5, 4.05), 0.5, color="ink", width=1.2, fill="white")
    say(c, 4.5, 4.05, "UVA")
    jar(c, 2.5, 3.95, "12M")
    quad(c, 1.55, 0.95, 5.45, 3.0, fill="white", colour="muted", width=0.5)
    lines(c, 1.7, 2.7, ("Ingredients: Aqua,", "Octocrylene, Butyl", "Methoxydibenzoyl-", "methane, Glycerin"), pos="right", step=0.46)
    say(c, 3.5, 0.58, "200 mL")
    c.path([(2.5, 3.42), (2.6, 3.25), (5.85, 3.25)], color=TEAL, width=0.8)
    for y0, y, words in ((5.75, 6.75, ("the ratio of two doses, for", "2 mg on each square centimetre")), (4.05, 5.0, ("UVA in a circle: protection of", "at least one third of the SPF")),
                         (3.25, 3.25, ("the open jar: good for 12", "months after the first opening")), (2.2, 1.5, ("the filters, by the names", "of the law"))):
        c.path([(5.05 if y0 == 4.05 else 5.85, y0), (6.7, y - 0.2)], color=TEAL, width=0.8)
        lines(c, 6.85, y, words, pos="right")
