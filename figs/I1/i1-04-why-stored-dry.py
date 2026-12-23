"""I1, Chapter 4, fig:hyd-stored-dry and fig:hyd-problem-hydride-label. The signs on a tin of a salt-like hydride, without a brand."""

from _i1_04 import FULL, card, page, pictogram, words

from chb.figlib import figure

COLOURS = "real"   # dark mode of the site keeps them


@figure("i1-04-why-stored-dry", size=(0.95 * FULL, 2.35), kind="drawing",
        alt="A closed grey tin with two hazard signs: a flame, and a liquid that eats into a hand and a metal bar. Beside it stand the two "
            "official statements. In contact with water releases flammable gases which may ignite spontaneously. Causes severe skin burns "
            "and eye damage.")
def stored_dry(c):
    page(c, 0.95 * FULL, 2.35)
    c.polygon([(0.6, 0.35), (4.9, 0.35), (4.9, 5.0), (0.6, 5.0)], fill="#C9CFD5", width=1.3)
    c.rounded_rect(0.42, 4.85, 5.08, 5.5, 0.1, fill="#AEB6BE", color="ink", width=1.3)
    c.polygon([(0.6, 1.0), (4.9, 1.0), (4.9, 4.2), (0.6, 4.2)], fill="white", width=0.8)
    pictogram(c, 1.72, 2.9, 0.98, "GHS02")
    pictogram(c, 3.78, 2.9, 0.98, "GHS05")
    c.text((2.75, 1.45), "KEEP DRY", size="small")
    words(c, 5.75, 4.85, (r"\textbf{H260}", "In contact with water releases", "flammable gases which may ignite", "spontaneously."), lead=0.46, size="small")
    words(c, 5.75, 2.35, (r"\textbf{H314}", "Causes severe skin burns", "and eye damage."), lead=0.46, size="small")


@figure("i1-04-problem-hydride-label", size=(0.85 * FULL, 2.6), kind="drawing",
        alt="An invented label. The upper edge with the name is torn off. Two hazard signs, a flame and a corrosive liquid, stand beside the "
            "word danger. The lines say: H260, in contact with water releases flammable gases which may ignite spontaneously. H314, causes "
            "severe skin burns and eye damage. Never use water on a fire.")
def hydride_label(c):
    page(c, 0.85 * FULL, 2.6)
    top = [(0.3, 5.5), (0.9, 5.95), (1.6, 5.55), (2.5, 6.15), (3.4, 5.7), (4.4, 6.25), (5.3, 5.8), (6.4, 6.3), (7.3, 5.75), (8.3, 6.2), (9.4, 5.7),
           (10.3, 6.1), (11.1, 5.6)]
    c.polygon([*top, (11.1, 0.3), (0.3, 0.3)], fill="#FFFDF5", width=1.1)
    pictogram(c, 1.5, 4.2, 0.95, "GHS02")
    pictogram(c, 1.5, 2.1, 0.95, "GHS05")
    c.text((2.85, 5.0), r"\textbf{DANGER}", pos="right", gap=0, size="normalsize")
    words(c, 2.85, 4.3, ("H260  In contact with water releases", "flammable gases which may ignite", "spontaneously."), lead=0.46, size="small")
    words(c, 2.85, 2.75, ("H314  Causes severe skin burns", "and eye damage."), lead=0.46, size="small")
    card(c, 2.75, 0.6, 9.3, 1.45, r=0.08, fill="#FDECEC", color="#BE123C", width=1.0)
    c.text((6.0, 1.02), r"\strut Never use water on a fire.")
