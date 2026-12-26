"""F7, Chapter 10, fig:cmb-check-lines. A diagram for a flat molecule with three outer atoms. Two lines join different rows."""

from _f7_10 import DARK, page, shelf, small_row, tie

from chb.figlib import WIDE, figure

LINES = [("s", "A1'"), ("p", "E'"), ("across", "A1'"), ("s", "E'")]
OF = {"s": "A1'", "p": "E'", "across": "A2''"}


@figure("f7-10-check-line-or-no-line", size=(WIDE, 2.1), kind="drawing",
        alt="Two columns. At the left the middle atom: an s cloud a1 prime, two p clouds in the plane e prime, and one p cloud across the plane a2 double prime. At the right the three outer atoms: a1 prime and the pair e prime. Four lines join them: a1 prime with a1 prime, e prime with e prime, a2 double prime with a1 prime, and a1 prime with e prime.")
def lines(c):
    page(c, WIDE, 2.1)
    assert sum(OF[a] != b for a, b in LINES) == 2
    c.text((3.0, 4.95), "middle atom")
    c.text((8.3, 4.95), "three outer atoms")
    left = {"s": shelf(c, 3.3, 0.9, 1.1, "", color=DARK)[1], "p": shelf(c, 3.3, 2.6, 1.1, "", many=2, color=DARK)[1], "across": shelf(c, 3.3, 3.9, 1.1, "", color=DARK)[1]}
    for k, (h, word) in {"s": (0.9, "s"), "p": (2.6, "two p in the plane"), "across": (3.9, "p across the plane")}.items():
        c.label((3.05, h), small_row(OF[k]), pos="left", gap=0)
        c.text((2.35, h), word, pos="left", gap=0, size="small", color="mutedtext")
    right = {"A1'": shelf(c, 7.4, 1.7, 1.1, small_row("A1'"), color=DARK, size="")[0], "E'": shelf(c, 7.4, 3.1, 1.1, small_row("E'"), many=2, color=DARK, size="")[0]}
    for a, b in LINES:
        tie(c, left[a], right[b], color="muted", width=1.1, dash="solid")
