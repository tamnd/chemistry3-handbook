"""S13, Chapter 12, fig:dec-chain-of-118. The chain of alpha decays that starts at oganesson-294."""

from _s13 import page
from _s13_12 import ALPHA, HALF, alpha, frame, heap

from chb.figlib import FULL, figure

CHAIN = (("Og", 294, 118, "0.58 ms"), ("Lv", 290, 116, "8.3 ms"), ("Fl", 286, 114, "0.17 s"), ("Cn", 282, 112, "0.96 ms"))
for (_, _a, _z, _), (_, _b, _y, _) in zip(CHAIN, CHAIN[1:]):
    assert _a - 4 == _b and _z - 2 == _y
assert [HALF[f"{s}-{a}"] for s, a, _, _ in CHAIN] == [0.58e-3, 8.3e-3, 0.166, 0.96e-3]


@figure("s13-12-chain-of-118", size=(FULL, 2.3), kind="mechanism",
        alt="Four boxes in a row, joined by arrows: oganesson-294 with 118 and a half-life of 0.58 milliseconds, livermorium-290 with "
            "116 and 8.3 milliseconds, flerovium-286 with 114 and 0.17 seconds, copernicium-282 with 112 and 0.96 milliseconds. At "
            "each of the three arrows an alpha particle leaves. After the last box the nucleus breaks into two parts.")
def chain(c):
    page(c, FULL, 2.3)
    y, w = 2.6, 1.6
    for k, (s, a, z, t) in enumerate(CHAIN):
        x = 0.35 + 2.75 * k
        frame(c, x, y - 0.75, x + w, y + 0.75, colour="ink", fill="white", width=1.0)
        c.label((x + w / 2, y), rf"{{}}^{{{a}}}_{{{z}}}\mathrm{{{s}}}", pos="center", size="large")
        c.text((x + w / 2, y - 1.15), t, size="footnotesize")
        c.arrow((x + w + 0.1, y), (x + 2.65, y), color="ink", width=1.0)
        if k < 3:
            c.arrow((x + w + 0.5, y + 0.12), (x + w + 0.85, y + 1.3), color=ALPHA, width=1.1)
            alpha(c, x + w + 0.95, y + 1.75, 0.14)
    x = 0.35 + 2.75 * 4 + 0.75
    heap(c, x, y + 0.65, 30, 42, 0.055)
    heap(c, x, y - 0.65, 28, 40, 0.055)
    c.text((x, y - 1.6), "breaks in two", size="footnotesize")
    c.text((6.0, 0.45), "Half-life of each nucleus under its box", size="footnotesize")
