"""F3, Chapter 12, fig:awt-lead-has-parents. Three isotopes of lead and the atoms that they come from. The bar shows how much
of each parent has decayed since the Earth was formed: half-lives from refs/usgsclocks2001.yaml, age from refs/usgsage2007.yaml."""

from _f3_12 import HEAVY, LIGHT, OTHER, tint

from chb.figlib import FULL, figure

AGE = 4.54                                # thousand million years
PARENTS = (("²³⁸U", 4.5, "4.5 thousand million", "²⁰⁶Pb"), ("²³⁵U", 0.704, "0.704 thousand million", "²⁰⁷Pb"),
           ("²³²Th", 14.0, "14 thousand million", "²⁰⁸Pb"))
GONE = [1 - 2 ** (-AGE / h) for _, h, _, _ in PARENTS]
assert [round(100 * g) for g in GONE] == [50, 99, 20]


@figure("f3-12-lead-has-parents", size=(FULL, 2.5), kind="drawing",
        alt="Four rows. Uranium-238 with a half-life of 4.5 thousand million years becomes lead-206, and half of it has decayed since "
            "the Earth was formed. Uranium-235, 0.704 thousand million years, becomes lead-207, and 99 percent has decayed. Thorium-232, 14 "
            "thousand million years, becomes lead-208, and 20 percent has decayed. Lead-204 has no parent.")
def lead_has_parents(c):
    def box(x, y, words, colour):
        c.polygon([(x - 0.62, y - 0.36), (x + 0.62, y - 0.36), (x + 0.62, y + 0.36), (x - 0.62, y + 0.36)],
                  fill=tint(colour, 0.82), color=colour, width=0.9)
        c.text((x, y), words, color=colour)
    c.text((0, 0.85), "parent")
    c.text((2.9, 0.85), "half-life in years")
    c.text((5.9, 0.85), "daughter")
    c.text((9.6, 0.85), "part of the parent that has decayed")
    for k, ((name, _, words, lead), gone) in enumerate(zip(PARENTS, GONE, strict=True)):
        y = -1.05 * k
        box(0, y, name, OTHER)
        c.arrow((0.75, y - 0.12), (5.1, y - 0.12), width=1.0)
        c.text((2.9, y + 0.17), words, size="footnotesize")
        box(5.9, y, lead, LIGHT)
        c.polygon([(7.4, y - 0.2), (11.0, y - 0.2), (11.0, y + 0.2), (7.4, y + 0.2)], color="muted", width=0.7)
        c.polygon([(7.4, y - 0.2), (7.4 + 3.6 * gone, y - 0.2), (7.4 + 3.6 * gone, y + 0.2), (7.4, y + 0.2)], fill=tint(HEAVY, 0.55),
                  color=HEAVY, width=0.7)
        c.text((11.15, y), f"{100 * gone:.0f}\\%", pos="right", gap=0, color=HEAVY)
    y = -3.15
    c.text((2.9, y), "no parent, there from the start", size="footnotesize")
    box(5.9, y, "²⁰⁴Pb", "#555555")
