"""I2, Chapter 7, fig:hmp-three-views. A nickel ion goes from the gas into water: what one sees, the particles, the heat."""

from _i2_07 import HUE, METAL, page, panel, say
from _i2_complex import octahedron
from chb.figlib import FULL, figure


@figure("i2-07-three-views-ion-goes-in-water", size=(FULL, 2.7), aspect="auto", kind="three-views",
        alt="Three panels. What you see: a beaker with green water, the colour of nickel two plus. The particles: a single nickel ion without neighbours, an arrow, and the ion with six water molecules round it. The count: one mole of nickel ions goes "
            "from the gas into water and gives out 2984 kJ.")
def three_views(c):
    page(c, FULL, 2.7)
    for x0, x1, words in ((0.1, 3.5, "what you see"), (3.65, 9.35, "the particles"), (9.5, 13.35, "the count")):
        panel(c, x0, 0.1, x1, 6.75)
        say(c, (x0 + x1) / 2, 6.4, words, hue="muted")
    c.polygon([(0.85, 3.9), (0.85, 1.45), (1.0, 1.3), (2.6, 1.3), (2.75, 1.45), (2.75, 3.9)], fill="#A7DDB9", color=None, width=0)
    c.path([(0.7, 4.95), (0.85, 4.8), (0.85, 1.45), (1.0, 1.3), (2.6, 1.3), (2.75, 1.45), (2.75, 4.95)], color=METAL, width=1.4)
    c.segment((0.85, 3.9), (2.75, 3.9), color="#15803D", width=0.9)
    say(c, 1.8, 0.75, "nickel(II) in water", small=True)
    c.circle((4.45, 3.7), 0.3, fill="#CBD5E1", width=1.1)
    c.label((4.45, 3.7), r"\mathrm{Ni}", pos="center", size="footnotesize", tick=True)
    c.label((4.8, 4.1), "2+", pos="center", gap=0, size="footnotesize")
    c.arrow((5.05, 3.7), (5.75, 3.7), width=1.4)
    octahedron(c, 7.6, 3.7, "Ni", ["H2O"] * 6, s=1.4, r=0.4)
    c.label((9.0, 5.4), "2+", pos="center", gap=0, size="footnotesize")
    say(c, 4.55, 0.75, "in the gas", small=True)
    say(c, 7.6, 0.75, "in water, with six near it", small=True)
    c.label((11.42, 4.9), r"\mathrm{Ni^{2+}(g)}", pos="center", gap=0)
    c.arrow((11.42, 4.5), (11.42, 3.55), width=1.4)
    c.label((11.42, 3.15), r"\mathrm{Ni^{2+}(aq)}", pos="center", gap=0)
    say(c, 11.42, 2.0, "2984 kJ/mol", bold=True, hue=HUE["Ni"])
    say(c, 11.42, 1.5, "given out as heat", small=True)
