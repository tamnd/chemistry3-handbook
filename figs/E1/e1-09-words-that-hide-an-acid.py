"""E1, Chapter 9, fig:scl-hidden-acid. Four invented packs, and an acid in each of them."""

from _e1 import page
from _e1_label import pack

from chb.figlib import FULL, figure

PACKS = (("Descaler", "box", ("citric acid",)), ("Toilet cleaner", "bottle", ("hydrochloric acid,", "a surfactant")), ("Rust remover", "bottle", ("oxalic acid,", "water")),
         ("Vinegar", "bottle", ("acetic acid,", "water")))


@figure("e1-09-words-that-hide-an-acid", size=(FULL, 1.9), kind="drawing",
        alt="Four closed packs with invented labels: a descaler with citric acid, a toilet cleaner with hydrochloric acid, a rust remover with oxalic "
            "acid, and vinegar with acetic acid. Under all of them stands: an acid, so never near bleach.")
def packs(c):
    page(c, FULL, 1.9)
    for k, (name, kind, lines) in enumerate(PACKS):
        pack(c, 0.08 + 3.36 * k, 1.05, 3.2, 3.1, name, lines, colour="#BE123C", head="Contains:", kind=kind, marks=(0,))
    c.segment((0.1, 0.8), (13.36, 0.8), color="#BE123C", width=1.4)
    c.text((6.72, 0.4), "four names on the front, one word on the back: an acid. None of them goes near bleach.", pos="center")
