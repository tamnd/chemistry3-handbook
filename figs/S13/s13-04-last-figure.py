"""S13, Chapter 4, fig:iso-last-figure. Four numbers of the wall table: how many figures they have, and why."""

from _s13 import page
from _s13_04 import HEAVY, LIGHT, MEAN

from chb.figlib import FULL, figure, tint

BANDS = {"Pb": (206.14, 207.94), "Cl": (35.446, 35.457), "C": (12.0096, 12.0116), "Au": (196.966570, 196.966570)}      # refs/ciaaw2026.yaml
assert [f"{b - a:.4f}" for a, b in BANDS.values()] == ["1.8000", "0.0110", "0.0020", "0.0000"]
CARDS = (("Pb", "207.2", "1.8 u", "four, from uranium", "and thorium too", HEAVY), ("Cl", "35.45", "0.011 u", "two, and the shares", "differ a little", MEAN),
         ("C", "12.011", "0.002 u", "two, and one of", "them is rare", MEAN), ("Au", "196.966 570", "none", "one isotope,", "nothing to mix", LIGHT))


@figure("s13-04-last-figure", size=(FULL, 2.2), kind="drawing",
        alt="Four fields of the wall table with the width of the band in nature. Lead, 207.2, has a band of 1.8 u, for it has four isotopes, and some of it "
            "comes from uranium and thorium. Chlorine, 35.45, has 0.011 u. Carbon, 12.011, has 0.002 u. Gold, 196.966570, has no band, "
            "because it has one isotope.")
def cards(c):
    page(c, FULL, 2.2)
    for k, (s, value, band, one, two, ink) in enumerate(CARDS):
        x = 0.25 + 3.28 * k
        c.rounded_rect(x, 2.5, x + 3.1, 4.75, 0.1, color=ink, width=1.1, fill=tint(ink, 0.9))
        c.label((x + 1.55, 4.15), rf"\mathrm{{{s}}}", pos="center", size="large")
        c.label((x + 1.55, 3.15), value, pos="center", size="large", tick=True)
        c.text((x + 1.55, 2.0), f"band: {band}", pos="center", color=ink)
        c.text((x + 1.55, 1.35), one, pos="center", size="footnotesize", color="mutedtext")
        c.text((x + 1.55, 0.9), two, pos="center", size="footnotesize", color="mutedtext")
    c.text((0.25, 5.2), "more figures on the wall", pos="right", gap=0, color="mutedtext")
    c.arrow((4.6, 5.2), (12.9, 5.2), color="muted", width=1.0)
