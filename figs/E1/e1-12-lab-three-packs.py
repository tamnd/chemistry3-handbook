"""E1, Chapter 12, fig:pil-three-packs. The three invented packs of the paper lab."""

from _e1 import page
from _e1_label import pack

from chb.figlib import FULL, figure

DOUBLE = ["do not take with other", "products that contain", "substance A"]
PACKS = (("Red Toucan", "against pain", ["film-coated tablets", "one tablet has", "substance A 500 mg", "others: maize starch,", "povidone, magnesium", "stearate, hypromellose", *DOUBLE], "#B91C1C"),
         ("Mint Cloud", "hot drink for a cold", ["powder for a drink", "one bag has", "substance A 500 mg", "substance C 10 mg", "others: sugar, citric", "acid, mint aroma", *DOUBLE], "#0F6868"),
         ("Night Owl", "for the night", ["prolonged-release tablets", "one tablet has", "substance B 25 mg", "others: lactose,", "hypromellose,", "magnesium stearate", "swallow whole,", "do not crush or chew"], "#3B3B8C"))
ACTIVE = [{t.split()[1] for t in p[2][:4] if t.startswith("substance")} for p in PACKS]
assert ACTIVE == [{"A"}, {"A", "C"}, {"B"}]
assert [any("lactose" in t for t in p[2]) for p in PACKS] == [False, False, True]


@figure("e1-12-lab-three-packs", size=(FULL, 2.35), kind="drawing",
        alt="Red Toucan, against pain: film-coated tablets with substance A 500 mg, maize starch, povidone, magnesium stearate and hypromellose. Mint Cloud, hot drink for a cold: powder, substance A 500 mg and "
            "substance C 10 mg, sugar, citric acid, mint aroma. Both: do not take with other products that contain substance A. Night Owl, for the night: prolonged-release tablets, substance B 25 mg, lactose, "
            "hypromellose, magnesium stearate; swallow whole, do not crush or chew.")
def three(c):
    page(c, FULL, 2.35)
    for k, (name, use, lines, col) in enumerate(PACKS):
        pack(c, 0.15 + 4.5 * k, 0.1, 4.15, 5.65, name, lines, colour=col, head=use)
