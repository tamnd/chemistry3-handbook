"""S14, Chapter 1, fig:tie-loners. Five gases whose atoms stay single at room temperature."""

from _s14_01 import page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("s14-01-loners", size=(FULL, 1.55), kind="particles",
        alt="Five boxes with the names helium, neon, argon, krypton and xenon. In each box six single atoms fly about, and no two of them hold together. "
            "The atoms get larger from helium to xenon.")
def loners(c):
    page(c, FULL, 1.55)
    for k, (s, name) in enumerate((("He", "helium"), ("Ne", "neon"), ("Ar", "argon"), ("Kr", "krypton"), ("Xe", "xenon"))):
        x = 0.1 + 2.7 * k
        ch.fill(c, ch.box(c, x, 0.65, x + 2.5, 3.8), {s: 6}, r=0.27, state="gas", seed=k + 2, show="symbol")
        c.text((x + 1.25, 0.28), name, pos="center")
