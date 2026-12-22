"""F4, Chapter 3, fig:sal-three-charges. The charge of sulfate, the oxidation number and the formal charge of sulfur."""

from _f4_oxo import brackets, oxo, page
from _f4_tags import MARK

from chb.figlib import FULL, figure

# the formal charge of sulfur is 6 valence electrons less one for each bond: 2 + 2 + 1 + 1 bonds, no lone pair
assert 6 - (2 + 2 + 1 + 1) == 0 and 6 + 4 * -2 == -2
PANELS = ((r"2-", "charge of the ion", "measured"), (r"+6", "oxidation number of S", "from the four rules"),
          (r"0", "formal charge of S", "from this drawing"))


@figure("f4-03-three-kinds-of-charge", size=(FULL, 2.15), aspect="auto", kind="structure",
        alt="Three drawings of the sulfate ion. First, the ion in brackets with two negative charges outside: the charge "
            "of the ion, measured. Second, sulfur with plus six and each oxygen with minus two: the oxidation numbers, "
            "from the four rules. Third, sulfur with two double and two single bonds: the formal charge of sulfur is "
            "zero in this drawing.")
def three_kinds_of_charge(c):
    page(c, FULL, 2.15)
    y = 3.75
    for i, (number, words, source) in enumerate(PANELS):
        x = 2.1 + 4.6 * i
        c.label((x, 1.72), number, pos="center", color=MARK, size="large")
        c.text((x, 1.0), r"\strut " + words)
        c.text((x, 0.5), r"\strut " + source, color="muted")
        if i == 0:
            c.label((x, y), r"\mathrm{SO_4}", pos="center")
            brackets(c, x, y, "2-", r=0.8)
        elif i == 1:
            c.label((x, y), r"\mathrm{S}", pos="center")
            c.label((x + 0.34, y + 0.32), "+6", pos="center", color=MARK, size="footnotesize", tick=True)
            for u, v in ((1.15, 0), (0, 1.1), (-1.15, 0), (0, -1.1)):
                c.label((x + u, y + v), r"\mathrm{O}", pos="center")
                c.label((x + u + 0.36, y + v + 0.3), "-2", pos="center", color=MARK, size="footnotesize", tick=True)
        else:
            oxo(c, x, y, "S", (1, 2, 1, 2), minus=(0, 2))
            c.label((x + 0.3, y + 0.3), "0", pos="center", color=MARK, size="footnotesize", tick=True)
