"""T1, Chapter 4, Section 5. fig:rxb-check-count-reactions. Three equations of carbon and oxygen."""

from _t1 import page, words
from _t1_04 import TEX, card, same

from chb.figlib import FULL, figure

H = 2.0
EQS = (({"C": 1, "O2": 1}, {"CO2": 1}), ({"C": 2, "O2": 1}, {"CO": 2}), ({"CO": 2, "O2": 1}, {"CO2": 2}))
for _a, _b in EQS:
    same(_a, _b)
for _s in ("C", "O2", "CO", "CO2"):                                              # twice the first is the second plus the third
    _n = [b.get(_s, 0) - a.get(_s, 0) for a, b in EQS]
    assert 2 * _n[0] == _n[1] + _n[2]


@figure("t1-04-check-count-reactions", size=(FULL, H), kind="drawing",
        alt="A card with three equations. Carbon and oxygen give carbon dioxide. Two carbon and oxygen give two carbon monoxide. Two carbon monoxide and oxygen give two carbon dioxide. Beside it the question how many of them are new.")
def way(c):
    page(c, FULL, H)
    card(c, 0.6, 0.4, 8.4, 4.7)
    for y, (a, b) in zip((3.9, 2.55, 1.2), EQS):
        for x, (s, n) in zip((2.0, 4.0), a.items()):
            words(c, x, y, "$" + (rf"{n}\," if n > 1 else "") + TEX[s][1:])
        words(c, 3.0, y, "$+$")
        c.arrow((4.75, y), (5.75, y), width=1.1)
        ((s, n),) = b.items()
        words(c, 6.7, y, "$" + (rf"{n}\," if n > 1 else "") + TEX[s][1:])
    words(c, 10.9, 2.55, ["How many of them", "are new?"])
