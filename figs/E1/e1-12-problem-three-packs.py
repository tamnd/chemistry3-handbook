"""E1, Chapter 12, fig:pil-problem-three-packs. Three invented packs; two of them have one substance under two names."""

from _e1 import page
from _e1_label import pack

from chb.figlib import FULL, figure

PACKS = (("Green Comet", "against pain", ["one tablet has", "paracetamol 500 mg"], "#2F7D32"), ("Quiet Hill", "against pain", ["one tablet has", "ibuprofen 200 mg"], "#8A5A00"),
         ("Blue Kite", "for a cold", ["one bag has", "acetaminophen 500 mg"], "#1D4ED8"))
ONE = {"paracetamol": "acetaminophen"}                 # two names of one substance
FIRST = [p[2][1].split()[0] for p in PACKS]
FIRST = [ONE.get(n, n) for n in FIRST]
assert FIRST[0] == FIRST[2] != FIRST[1]


@figure("e1-12-problem-three-packs", size=(FULL, 1.4), kind="drawing",
        alt="Three invented packs. Green Comet, against pain: paracetamol 500 mg. Quiet Hill, against pain: ibuprofen 200 mg. Blue Kite, for a cold: acetaminophen 500 mg.")
def three(c):
    page(c, FULL, 1.4)
    for k, (name, use, lines, col) in enumerate(PACKS):
        pack(c, 0.15 + 4.5 * k, 0.1, 4.15, 3.3, name, lines, colour=col, head=use)
