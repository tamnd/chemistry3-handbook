"""E1, Chapter 1, fig:soa-same-tail-other-head. Stearic acid, the stearate ion and a fat with three such tails."""

from dataclasses import replace

from _e1 import MINUS, page
from _e1_01 import STRUT, tint

from chb.figlib import FILL, FULL, figure
from chb.figlib import molecules as mo

ACID = mo.structure("structures/stearic-acid.yaml")
STEARATE = mo.structure("structures/octadecanoate.yaml")
FATS = mo.structure("structures/tristearin.yaml")
FATS = replace(FATS, xy=[(-x, y) for x, y in FATS.xy])          # the tails to the left, as in the two others


@figure("e1-01-same-tail-other-head", size=(FULL, 2.9), kind="structure",
        alt="Three formulas with the same zigzag tails of 18 carbon atoms. Stearic acid ends in a group with O and OH and has no charge. Stearate ends in "
            "the same group without the hydrogen, with a minus. The fat has three tails that are tied to one small piece of three carbon atoms, and no charge.")
def same_tail(c):
    page(c, FULL - 0.12, 2.75)
    d = mo.skeletal(c, ACID, at=(0.6, 6.35), bond=0.5)
    e = mo.skeletal(c, STEARATE, at=(0.6, 4.85), bond=0.5)
    o = [p for p, a in zip(e.at, STEARATE.atoms, strict=True) if a.symbol == "O"]
    c.circle((sum(p[0] for p in o) / 2 - 0.1, sum(p[1] for p in o) / 2), 0.72, color=None, fill=tint(MINUS, 0.78), layer=FILL)
    f = mo.skeletal(c, FATS, at=(1.17, 2.55), bond=0.5)
    for y, name, words in ((6.5, "stearic acid", "no charge: candles"), (4.85, "stearate", "a charge: soap"), (2.6, "a fat", "three tails, no charge")):
        c.text((9.75, y + 0.25), STRUT + name, pos="right", gap=0)
        c.text((9.75, y - 0.2), STRUT + words, pos="right", gap=0, color="mutedtext")
