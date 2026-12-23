"""P4, Chapter 10, fig:whl-limits. From a glow to a border: a time line without any number of a limit."""

from _p4_10 import BACK, FORWARD, FULL, GREY, HIDDEN, card, lines, page, tint

from chb.figlib import figure

STOPS = ((1.35, "18th century", GREY, ("phosphorus glows", "in air, and not", "in pure oxygen")),
         (4.0, "1923", HIDDEN, ("Christiansen and", "Kramers: one", "carrier gives two")),
         (6.7, "1926", BACK, ("Khariton and Valta:", "a sharp border.", "Bodenstein: it", "must be wrong")),
         (9.4, "then", BACK, ("Semenov and", "Hinshelwood: a", "second border at", "high pressure")),
         (12.1, "1956", FORWARD, ("Nobel Prize", "for Semenov and", "Hinshelwood")))


@figure("p4-10-story-of-the-limits", size=(FULL, 2.0), aspect="auto", kind="map",
        alt="A time line with five stops. Eighteenth century: phosphorus glows in air and not in pure oxygen. 1923: Christiansen and Kramers, one "
            "carrier gives two. 1926: Khariton and Valta find a sharp border, and Bodenstein says it must be wrong. Then: Semenov and Hinshelwood "
            "find a second border at high pressure. 1956: the Nobel Prize for the two.")
def story(c):
    page(c, FULL, 2.0)
    y = 3.95
    c.segment((0.15, y), (2.55, y), color="muted", width=1.2)
    c.segment((2.85, y), (13.3, y), color="muted", width=1.2)
    for x in (2.6, 2.75):
        c.segment((x - 0.06, y - 0.18), (x + 0.1, y + 0.18), color="muted", width=1.0)
    for x, year, colour, words in STOPS:
        c.point((x, y), color=colour, r=3.4)
        c.text((x, y + 0.5), year, pos="center", color=colour)
        card(c, x - 1.28, 0.95, x + 1.28, 3.55, tint(colour, 0.3))
        lines(c, x, 3.18, *words, step=0.56)
    c.text((13.3, 0.4), "the distances are not to scale", pos="left", gap=0, color="muted")
