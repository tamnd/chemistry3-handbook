"""F2, Chapter 8, fig:dis-summary-map. Two questions that choose between boiling out and offering a better place."""

from _f2_08 import GOOD, PUSH, WATER, tint

from chb.figlib import FULL, figure


def box(c, x, y, w, h, lines, colour, fill=0.85):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.2, fill=tint(colour, fill), color=colour, width=1.1)
    for i, words in enumerate(lines):
        c.text((x, y + 0.36 * (len(lines) - 1) - 0.72 * i), r"\strut " + words, gap=0, size="small" if i else None)


@figure("f2-08-summary-which-way", size=(FULL, 3.2), kind="map",
        alt="A map. First question: do the two liquids lie in two layers? Yes: a separating funnel. No: does only one of them boil in reach? Yes: a simple distillation. Do both boil? Yes: "
            "one distillation if they are far apart, and again and again if they are close. The substance is dissolved in water and does not boil: offer it a solvent, in two or three portions.")
def which(c):
    c.view(0, 24, 0, 13.6)
    ink = "#5F6B78"
    box(c, 5.6, 12.2, 10.6, 2.0, ["Are there two layers?"], ink)
    box(c, 18.6, 12.2, 9.6, 2.0, ["separating funnel", "test, vent, keep both"], WATER)
    box(c, 5.6, 8.4, 10.6, 2.0, ["Does only one of them boil?"], ink)
    box(c, 18.6, 8.4, 9.6, 2.0, ["one distillation", "the rest stays behind"], PUSH)
    box(c, 5.6, 4.6, 10.6, 2.0, ["Do both of them boil?"], ink)
    box(c, 18.6, 4.6, 9.6, 2.0, ["far apart: one distillation", "close together: again and again"], PUSH)
    box(c, 5.6, 1.2, 10.6, 2.0, ["Does a second liquid hold it better?"], ink)
    box(c, 18.6, 1.2, 9.6, 2.0, ["extraction", "two or three small portions"], GOOD)
    for y in (12.2, 8.4, 4.6, 1.2):
        c.arrow((11.0, y), (13.7, y), color="ink", width=1.2)
        c.text((12.3, y), "yes", pos="above", size="footnotesize")
    for a, b in ((11.2, 9.4), (7.4, 5.6), (3.6, 2.2)):
        c.arrow((5.6, a), (5.6, b), color="ink", width=1.2)
        c.text((5.7, (a + b) / 2), "no", pos="right", size="footnotesize")
