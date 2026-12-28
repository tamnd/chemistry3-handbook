"""Q2, Chapter 1, fig:pln-same-digits. Two programs with one model, and one program with three sets of functions."""
from _q2_01 import FULL, GOOD, HYBRID, STRUT, WATER, BAD, card, figure, lines, page, tint


@figure("q2-01-same-digits-two-programs", size=(FULL, 2.3), kind="drawing",
        alt="Two panels. Left, one model in two programs: both screens show minus 74.942079928192, and all digits are on green ground. "
            "Right, one program and three sets of functions: minus 74.96303, minus 76.02677 and minus 76.06705. The digits that differ from the last line are on red ground.")
def digits(c):
    page(c, FULL, 2.3)
    w = 0.196
    def number(x, y, digits, same, colour):
        c.polygon([(x - 0.05, y - 0.24), (x + w * same + 0.02, y - 0.24), (x + w * same + 0.02, y + 0.24), (x - 0.05, y + 0.24)], color=None, fill=tint(GOOD, 0.75))
        if same < len(digits):
            c.polygon([(x + w * same + 0.02, y - 0.24), (x + w * len(digits) + 0.05, y - 0.24), (x + w * len(digits) + 0.05, y + 0.24), (x + w * same + 0.02, y + 0.24)], color=None,
                      fill=tint(BAD, 0.8))
        for i, ch in enumerate(digits):
            c.text((x + w * (i + 0.5), y), STRUT + r"\texttt{%s}" % ch.replace("-", "−"), color=colour)
    card(c, 0.15, 0.25, 6.45, 5.1, color=HYBRID)
    card(c, 6.95, 0.25, 13.3, 5.1, color=HYBRID)
    lines(c, 3.3, 4.65, "one model, two programs", color=HYBRID)
    lines(c, 10.12, 4.65, "one program, three sets", color=HYBRID)
    for y, name in ((3.75, "the project in Virginia"), (2.1, "PySCF")):
        lines(c, 0.45, y, name, pos="right", color="muted")
        number(1.6, y - 0.6, "-74.942079928192", 16, "ink")
    last = "-76.06705"
    for y, name, key in ((3.6, "STO-3G", "sto-3g"), (2.4, "cc-pVDZ", "cc-pvdz"), (1.2, "cc-pV5Z", "cc-pv5z")):
        d = f"{WATER[key]:.5f}"
        same = next((i for i, (a, b) in enumerate(zip(d, last, strict=True)) if a != b), 9)
        lines(c, 7.25, y, name, pos="right", color="muted")
        number(9.6, y, d, same, "ink")
        assert (key, same) in (("sto-3g", 2), ("cc-pvdz", 5), ("cc-pv5z", 9))
