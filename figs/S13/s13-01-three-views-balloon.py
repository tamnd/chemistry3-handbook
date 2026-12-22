"""S13, Chapter 1, fig:ray-three-views. A balloon that was rubbed on hair: what you see, what the particles do, the signs."""

from _s13_01 import (
    ELECTRON,
    FULL,
    PROTON,
    RUBBER,
    balloon,
    electron,
    figure,
    proton,
    tint,
)
from chb.figlib import chem as ch

H = 9.0
PLUS = [(1.3, 1.1), (3.1, 0.75), (4.9, 1.2), (6.7, 0.7), (8.5, 1.1)]


def hair(c, n=11):
    c.path([(0.6, 0.25), (9.4, 0.25), (8.2, 1.45), (6.4, 2.1), (3.6, 2.1), (1.8, 1.45)], closed=True, color=None, fill=tint("#7C4A1E", 0.55))
    for i in range(n):
        x = 2.0 + 6.0 * i / (n - 1)
        y = 1.5 + 0.6 * (1 - ((x - 5) / 3.2) ** 2)
        lean = (5 - x) * 0.18
        c.curve([(x, y), (x + 0.3 * lean, y + 0.8), (x + lean, y + 1.7)], color="#7C4A1E", width=1.0)


@figure("s13-01-three-views-balloon", size=(FULL, 1.75), panels=3, kind="three-views",
        alt="Three panels. What you see: a balloon over a head of hair, and the hairs stand up toward it. What the particles do: "
            "the balloon has five minus and two plus, the hair has five plus and two minus, and arrows show that three minus went "
            "from the hair to the balloon. What the symbols say: balloon minus 3, hair plus 3, together 0.")
def three(see, do, symbols):
    ch.three_views(see, do, symbols, height=H)
    hair(see)
    balloon(see, 5, 6.4, 1.85, string=0)
    c = do
    c.rounded_rect(0.8, 5.6, 9.2, 8.3, 1.2, color=RUBBER, width=1.0, fill=tint(RUBBER, 0.85))
    c.rounded_rect(0.8, 0.6, 9.2, 3.3, 0.3, color="#7C4A1E", width=1.0, fill=tint("#7C4A1E", 0.85))
    r = 0.42
    for x in (2.0, 3.4):
        proton(c, x, 7.5, r)
        electron(c, x, 6.4, r)
    for x in (5.4, 6.8, 8.2):
        electron(c, x, 6.6, r)
        proton(c, x, 1.4, r)
        c.circle((x, 2.6), r, color=ELECTRON, width=0.7, dash="dashed")
        c.arrow((x, 3.15), (x, 6.05), color=ELECTRON, width=0.9)
    for x in (2.0, 3.4):
        proton(c, x, 1.4, r)
        electron(c, x, 2.6, r)
    c.text((2.7, 4.45), "3 went over", pos="center")
    c = symbols
    c.text((5, 8.0), "balloon", pos="center")
    c.label((5, 6.9), "2 - 5 = -3", pos="center", color=ELECTRON, size="large")
    c.text((5, 4.9), "hair", pos="center")
    c.label((5, 3.8), "5 - 2 = +3", pos="center", color=PROTON, size="large")
    c.segment((1.6, 2.6), (8.4, 2.6), color="muted", width=0.7)
    c.label((5, 1.5), "-3 + 3 = 0", pos="center", size="large")
