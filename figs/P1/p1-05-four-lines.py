"""P1, Chapter 5, fig:lin-four-lines. The four lines of hydrogen with their wavelengths in air (sansonetti2005) and the
gaps between them. The question mark stands where the reader may expect a fifth line."""

from _p1_05 import BALMER, CODES, Strip

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"   # dark mode of the site keeps them

GAPS = [round(a - b, 2) for a, b in zip(BALMER, BALMER[1:], strict=False)]
assert GAPS == [170.15, 52.08, 23.88]


@figure("p1-05-four-lines", size=(FULL, 1.75), kind="spectrum",
        alt="The spectrum of hydrogen between 380 and 680 nanometres with four lines at 656.28, 486.13, 434.05 and 410.17 "
            "nanometres. The gaps between them are 170, 52 and 24 nanometres, each smaller than the one before. A question "
            "mark stands left of the last line.")
def four_lines(c):
    s = Strip(c, 0, 13.3, 0, 1.1, lo=380, hi=680).ground().lines(CODES["H"], width=2.0)
    s.scale(range(400, 680, 50))
    for w in BALMER:
        c.text((s.x(w), 1.1), f"{w:.2f}", pos="above", gap=3, size="footnotesize")
    c.text((s.x(393), 0.55), "?", pos="center", color="white")
    for a, b, t in zip(BALMER, BALMER[1:], ("170", "52", "24"), strict=False):
        ph.dimension(c, (s.x(b), 1.85), (s.x(a), 1.85), t)
