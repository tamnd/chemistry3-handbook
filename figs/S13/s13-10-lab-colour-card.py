"""S13, Chapter 10, fig:tre-lab-colour-card. Seven fields with a number and a name, to give the colour of a cup a number."""

from _s13 import page
from _s13_10 import JUICE

from chb.figlib import FULL, figure

COLOURS = "real"
CARD = ((JUICE[1], "red"), (JUICE[3], "pink"), ("#A8488F", "pink-violet"), ("#6F4A94", "violet"), (JUICE[7], "blue"), (JUICE[9], "blue-green"), (JUICE[10], "green"),
        (JUICE[13], "yellow"))


@figure("s13-10-lab-colour-card", size=(FULL, 1.25), kind="drawing",
        alt="Eight coloured fields in a row with the numbers 1 to 8. 1 red, 2 pink, 3 pink-violet, 4 violet, 5 blue, 6 blue-green, 7 green, 8 yellow. Under 4 and 5 stands: "
            "water. An arrow from field 3 to the left says: acid. An arrow from field 6 to the right says: base.")
def card(c):
    page(c, FULL, 1.25)
    w = 1.6
    for i, (colour, name) in enumerate(CARD):
        x = 0.33 + w * i
        c.path([(x, 1.35), (x + w, 1.35), (x + w, 2.45), (x, 2.45)], closed=True, color="white", width=1.0, fill=colour)
        c.text((x + w / 2, 2.8), str(i + 1), pos="center")
        c.text((x + w / 2, 1.0), r"\strut " + name, pos="center", size="footnotesize")
    c.arrow((3.7, 0.35), (0.5, 0.35), color="ink", width=0.9)
    c.arrow((9.8, 0.35), (12.9, 0.35), color="ink", width=0.9)
    c.text((3.85, 0.35), r"\strut acid", pos="right")
    c.text((9.65, 0.35), r"\strut base", pos="left")
    c.text((0.33 + 4 * w, 0.35), r"\strut water", pos="center")
