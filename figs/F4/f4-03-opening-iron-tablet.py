"""F4, Chapter 3, fig:sal-opening. A bottle of iron tablets, and the three masses of its label as bars of true length.
The masses are those of the label in refs/dailymed2021.yaml."""

from _f4_label import bottle
from _f4_tags import COUNT, MARK, page, tint

from chb.figlib import FULL, figure

IRON, DRIED, FERROUS = 65, 202, 325      # mg


@figure("f4-03-opening-iron-tablet", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A brown bottle with the label ferrous sulfate, 325 mg, 100 tablets. Beside it one green tablet and three "
            "bars with the lengths of three masses: 65 mg of iron, 202 mg of dried ferrous sulfate, and 325 mg of "
            "ferrous sulfate. A question stands at the end: three masses, one tablet?")
def opening_iron_tablet(c):
    page(c, FULL, 2.6)
    x0, y0, x1, y1 = bottle(c, 1.95, 0.35, 3.3, 4.75, colour=COUNT)
    mid = (x0 + x1) / 2
    c.text((mid, y1 - 0.75), "FERROUS")
    c.text((mid, y1 - 1.25), "SULFATE")
    c.label((mid, y1 - 2.1), r"\mathbf{325\ mg}", pos="center", color=MARK)
    c.text((mid, y0 + 0.55), "100 tablets", color="muted")
    k, left = 6.6 / FERROUS, 5.0
    c.rounded_rect(left, 5.35, left + 1.25, 5.9, 0.27, fill=tint("#0D9488", 0.35), width=1.0)
    c.segment((left + 0.625, 5.42), (left + 0.625, 5.83), width=0.8)
    c.text((left + 1.5, 5.625), "one tablet holds, says the label,", pos="right", gap=0)
    for i, (mass, words, colour) in enumerate(((IRON, "of iron", COUNT), (DRIED, "of dried ferrous sulfate", MARK),
                                               (FERROUS, "of ferrous sulfate", MARK))):
        y = 4.05 - 1.4 * i
        c.polygon([(left, y), (left + k * mass, y), (left + k * mass, y + 0.42), (left, y + 0.42)],
                  fill=tint(colour, (0.35, 0.55, 0.8)[i]), color=colour, width=0.9)
        c.text((left, y + 0.72), f"{mass} mg {words}", pos="right", gap=0)
    c.text((left, 0.55), "Three masses, one tablet?", pos="right", gap=0, color=MARK)
