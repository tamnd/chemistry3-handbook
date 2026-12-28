"""T4, Chapter 6, Section 1. Where the sulfur of the United States came from in 2000."""

from _t4_06 import FULL, GONE, GREY, MASS, SULFUR, arrow, figure, flame, page, panel, rect, says, tint, words

H = 2.6


@figure("t4-06-sources-of-sulfur", size=(FULL, H), kind="graph",
        alt="Three upright bars for the sources of sulfur in the United States in 2000 in million tonnes: 8.4 from the cleaning of oil and natural gas, 1.0 as acid from metal works, and 0.9 from the last mine, which closed in August 2000.")
def way(c):
    page(c, FULL, H)
    for x, much, name, why, ink in ((2.4, 8.4, "oil and natural gas", "taken out because it must", MASS), (6.75, 1.0, "metal works", "caught as acid from the gas", MASS), (11.1, 0.9, "the last mine", "dug because somebody pays", GONE)):
        c.segment((x - 1.6, 1.4), (x + 1.6, 1.4), width=1.1)
        rect(c, x - 0.6, 1.4, x + 0.6, 1.4 + 0.44 * much, colour=ink, fill=tint(SULFUR, 0.4))
        words(c, x, 1.65 + 0.44 * much, f"{much:.1f}")
        words(c, x, 1.02, name)
        words(c, x, 0.5, why, colour="mutedtext")
    words(c, 11.1, 2.75, "closed in August 2000", colour=GONE)
    says(c, 13.3, 6.15, "measured, million tonnes of sulfur")
