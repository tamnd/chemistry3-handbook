"""B3, Chapter 9, fig:rbs-price. What one mole of amino acids costs in a chain, at 50 kJ/mol for each phosphate bond, and what the peptide bond itself needs."""

from _b3 import EDGE, note, page, tint
from _b3_01 import plot, words
from chb.figlib import FULL, figure

EACH, AMINO, LETTERS = 50.0, 110, 465                     # kJ/mol for a bond; amino acids in the chain and letters in the message of insulin
ONCE = 2 * LETTERS / AMINO * EACH
PARTS = ((2, "#1D4ED8", "loading"), (1, "#C2410C", "test"), (1, "#7C3AED", "shift"))


@figure("b3-09-price-of-a-protein", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Four bars on a scale in kilojoules per mole of amino acids. Making the chain: loading 100, test 50, shift 50, together 200. The message, if it is used once: 423. The message, if it is used 100 times: 4. What the peptide bond itself needs: 8 to 16.")
def price(c):
    page(c, FULL, 2.7)
    at = plot(c, 4.3, 1.3, 8.7, 5.0, (0, 450), (0, 4), range(0, 451, 100), (), "kJ per mole of amino acids")
    names = ("the chain", "the message, used once", "used 100 times", "the bond itself")
    for k, name in enumerate(names):
        words(c, 4.15, at(0, 3.5 - k)[1], name, "left")

    def bar(k, a, b, ink, text="", inside=True):
        p, q = at(a + 0.8, 3.5 - k), at(b, 3.5 - k)
        c.polygon([(p[0], p[1] - 0.36), (q[0], p[1] - 0.36), (q[0], p[1] + 0.36), (p[0], p[1] + 0.36)], fill=tint(ink, 0.35 if inside else 0.0), color="white", width=0.8)
        if text:
            words(c, (p[0] + q[0]) / 2 if inside else q[0] + 0.12, p[1], text, "center" if inside else "right")
    a = 0.0
    for n, ink, name in PARTS:
        bar(0, a, a + n * EACH, ink, name)
        a += n * EACH
    words(c, at(a, 3.5)[0] + 0.12, at(a, 3.5)[1], f"{a:.0f}", "right")
    bar(1, 0, ONCE, "#86198F")
    words(c, at(ONCE / 2, 2.5)[0], at(0, 2.5)[1], f"{ONCE:.0f}")
    bar(2, 0, ONCE / 100, "#86198F", f"{ONCE / 100:.0f}", False)
    bar(3, 0, 16, "#475569", "8 to 16", False)
    note(c, 13.0, 6.55, "computed")
    _ = EDGE
