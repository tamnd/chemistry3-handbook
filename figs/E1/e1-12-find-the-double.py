"""E1, Chapter 12, fig:pil-find-the-double. Three invented packs, two of them with the same active ingredient."""

from _e1 import page
from _e1_label import pack

from chb.figlib import FULL, figure

PACKS = (("Kravol", "against pain", ["substance A 500 mg", "starch, povidone"], "#B3471B"), ("Nochtan", "for the night", ["substance B 25 mg", "lactose, starch"], "#5B3E8C"),
         ("Hustinol hot", "against a cold", ["substance A 500 mg", "substance C 10 mg", "sugar, lemon aroma"], "#0F6868"))
FIRST = [{t.split()[1] for t in p[2] if t.startswith("substance")} for p in PACKS]
assert FIRST[0] & FIRST[2] == {"A"} and not FIRST[0] & FIRST[1] and not FIRST[1] & FIRST[2]


@figure("e1-12-find-the-double", size=(FULL, 1.55), kind="drawing",
        alt="Three invented packs. Kravol, against pain: substance A 500 mg. Nochtan, for the night: substance B 25 mg. Hustinol hot, against a cold: substance A 500 mg and substance C 10 mg. "
            "Each has other ingredients too.")
def double(c):
    page(c, FULL, 1.55)
    for k, (name, use, lines, col) in enumerate(PACKS):
        pack(c, 0.15 + 4.5 * k, 0.1, 4.15, 3.7, name, lines, colour=col, head=use)
