"""E1, Chapter 1, fig:soa-bar-liquid-syndet. Three invented packs: a soap, a liquid with other surfactants, and a bar without soap."""

from _e1 import page
from _e1_label import STRUT, pack

from chb.figlib import FULL, figure


@figure("e1-01-bar-liquid-syndet", size=(FULL, 1.95), kind="drawing",
        alt="Three invented packs. The bar of soap lists sodium palmate, sodium cocoate, water and glycerin, with the first two marked. The liquid lists water, "
            "sodium laureth sulfate, cocamidopropyl betaine and sodium chloride, with the second and the third marked. The soap-free bar lists sodium cocoyl "
            "isethionate, stearic acid and water, with the first marked.")
def bar_liquid_syndet(c):
    page(c, FULL, 1.95)
    packs = (("bar of soap", ("sodium palmate", "sodium cocoate", "water", "glycerin"), (0, 1), "box", "a soap"),
             ("liquid for hands", ("water", "sodium laureth sulfate", "cocamidopropyl betaine", "sodium chloride"), (1, 2), "bottle", "other surfactants"),
             ("soap-free bar", ("sodium cocoyl isethionate", "stearic acid", "water"), (0,), "box", "another surfactant"))
    for k, (name, lines, marks, kind, words) in enumerate(packs):
        x = 0.1 + 4.5 * k
        pack(c, x, 0.7, 4.25, 3.6, name, lines, marks=marks, kind=kind, colour=("#B45309", "#1D4ED8", "#0F6868")[k])
        c.text((x + 2.12, 0.33), STRUT + words)
