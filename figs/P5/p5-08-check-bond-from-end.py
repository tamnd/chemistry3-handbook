"""P5, Chapter 8, fig:fcp-check-end. Six invented numbers of a molecule X2; two of them give the bond."""

from _p5_08 import FULL, figure, page, say, says

WIDE, H = 0.9 * FULL, 2.55
ROWS = (("the first band of the row", "18,000"), ("the strongest band of the row", "26,000"), ("the end of the row", "30,000"),
        ("the first step of the row", "400"), ("one step of the molecule at rest", "600"), ("the second level of the atom X", "5,000"))


@figure("p5-08-check-bond-from-end", size=(WIDE, H), kind="drawing",
        alt="A list of six invented numbers in units of one per centimetre: first band of the row 18,000; strongest band 26,000; end of the row 30,000; first step of the row 400; one step of the molecule at rest 600; second level of the atom X 5,000.")
def draw(c):
    page(c, WIDE, H)
    say(c, 1.2, 6.0, "$\\mathrm{X_2}$, invented", color="mutedtext")
    say(c, 10.8, 6.0, "in cm⁻¹", pos="left", color="mutedtext")
    c.segment((1.0, 5.62), (11.0, 5.62), width=0.9)
    for k, (words, value) in enumerate(ROWS):
        y = 5.2 - 0.76 * k
        say(c, 1.2, y, words)
        say(c, 10.8, y, value, pos="left")
        c.segment((1.0, y - 0.38), (11.0, y - 0.38), color="light", width=0.7)
    says(c, 11.0, 0.35, "invented")
