"""S15, Chapter 5, fig:pct-hundred-grams-trick. The slip of dish A, 100 g as 100 small squares, and the grams of each element."""

from _s15 import MARK, page
from _s15_05 import hue, hundred, slip, slip_of, words

from chb.figlib import FULL, figure

A = slip_of({"C": 1, "H": 2, "O": 1})
assert A == [("C", "40.0"), ("H", "6.7"), ("O", "53.3")]


@figure("s15-05-hundred-grams-trick", size=(FULL, 1.75), kind="drawing",
        alt="The slip of dish A with C 40.0, H 6.7 and O 53.3 percent. An arrow with the words take 100 g. A square of 100 small squares, one for each gram: 40.0 g of C, 6.7 g of H and 53.3 g of O.")
def f(c):
    page(c, FULL, 1.75)
    slip(c, 1.7, 3.2, A, w=2.7)
    c.arrow((3.4, 2.25), (5.5, 2.25), color=MARK, width=1.2)
    c.text((4.45, 2.35), "take 100 g", pos="above", color=MARK)
    look = {"C": hue("C", 0.45), "H": "white", "O": hue("O", 0.45)}
    hundred(c, 5.9, 0.3, 3.8, [(float(p), look[s]) for s, p in A])
    for y, (s, p) in zip((1.05, 2.0, 3.1), A, strict=True):
        words(c, 10.0, y, f"{p} g of {s}", pos="right", gap=0)
