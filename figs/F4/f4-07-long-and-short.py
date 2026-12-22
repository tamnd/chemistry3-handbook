"""F4, Chapter 7, fig:arr-long-and-short. Three mixtures in balance: the share on the right side, and the arrow."""

import math

from _f4_arrows import both
from _f4_tags import page

from chb.figlib import FULL, figure

H = 2.35
KA, KW = 10**-4.76, 10**-9.25               # acetic acid and the ammonium ion, iupac2026
CONC = 0.83


def even(k):
    """The share that has gone over when two substances start in equal amounts and give two: x/(1 - x) is the root of K."""
    return math.sqrt(k) / (1 + math.sqrt(k))


SHARES = [KA / 2 / CONC * (math.sqrt(1 + 4 * CONC / KA) - 1), even(4.0), even(KA / KW)]
assert [round(100 * s, 1) for s in SHARES] == [0.5, 66.7, 99.4]
A = r"\mathrm{CH_3COOH}"
ROWS = [(A + r" + \mathrm{H_2O}", r"\mathrm{CH_3COO^-} + \mathrm{H_3O^+}", 0.5, 1.5, "0.5\\%"),
        (A + r" + \mathrm{C_2H_5OH}", r"\mathrm{CH_3COOC_2H_5} + \mathrm{H_2O}", 1.35, 0.85, "67\\%"),
        (A + r" + \mathrm{NH_3}", r"\mathrm{CH_3COO^-} + \mathrm{NH_4^+}", 1.5, 0.5, "99.4\\%")]


@figure("f4-07-long-and-short", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three rows with a bar at the right end. Acetic acid and water: the arrow to the left is much longer, and the bar is "
            "nearly empty, 0.5 percent. Acetic acid and ethanol: the arrow to the right is somewhat longer, 67 percent. Acetic "
            "acid and ammonia: the arrow to the right is much longer, 99.4 percent.")
def long_and_short(c):
    page(c, FULL, H)
    x0, w = 9.75, 2.2
    c.text((x0 + w / 2, 5.6), "share on the right side", color="muted")
    for i, ((left, right, go, back, words), share) in enumerate(zip(ROWS, SHARES, strict=True)):
        y = 4.55 - 1.75 * i
        c.label((3.55, y), left, pos="left", gap=0)
        long = max(go, back)
        both(c, (4.55 - long / 2, y), go, back=back, width=0.9)
        c.label((5.55, y), right, pos="right", gap=0)
        c.rounded_rect(x0, y - 0.21, x0 + w, y + 0.21, 0.02, color="ink", width=0.7)
        c.polygon([(x0, y - 0.21), (x0 + w * share, y - 0.21), (x0 + w * share, y + 0.21), (x0, y + 0.21)], fill="accent", color=None)
        c.text((x0 + w + 0.12, y), words, pos="right", gap=0)
