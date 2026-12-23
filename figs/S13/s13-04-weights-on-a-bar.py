"""S13, Chapter 4, fig:iso-weights-on-a-bar. Three mixtures of the same two isotopes and the place where each bar is level. The figure
that moves is interactive/weights-on-a-bar."""

from _s13 import page
from _s13_04 import HEAVY, ISO, LIGHT, MEAN

from chb.figlib import FULL, figure, tint

M1, M2 = (m for _, m, _ in ISO["Cl"])
MIX = (10, 50, 90)
AT = [M1 + n / 100 * (M2 - M1) for n in MIX]
assert [f"{a:.2f}" for a in AT] == ["35.17", "35.97", "36.77"]


@figure("s13-04-weights-on-a-bar", size=(FULL, 2.7), kind="drawing",
        alt="Three bars, one under the other, each with the light isotope of chlorine on the left and the heavy one on the right. With 10 heavy "
            "atoms among 100 the foot stands at 35.17, with 50 at 35.97 in the middle, and with 90 at 36.77.")
def mixtures(c):
    page(c, FULL, 2.7)
    a, b = 3.3, 10.3
    for k, (n, at) in enumerate(zip(MIX, AT, strict=True)):
        y = 4.95 - 2.05 * k
        c.segment((a - 0.5, y), (b + 0.5, y), color="ink", width=2.2)
        for x, m, ink, name in ((a, 100 - n, LIGHT, 35), (b, n, HEAVY, 37)):
            r = 0.075 * m ** 0.5
            c.circle((x, y + r + 0.05), r, color=ink, width=0.9, fill=tint(ink, 0.6))
            c.text((x + (-1 if x == a else 1) * 0.95, y + 0.35), f"{m}", pos="left" if x == a else "right", gap=0, color=ink)
            if k == 0:
                c.text((x, y + 1.7), f"chlorine-{name}", pos="center", color=ink, size="footnotesize")
        f = a + (at - M1) / (M2 - M1) * (b - a)
        c.polygon([(f, y - 0.05), (f - 0.28, y - 0.6), (f + 0.28, y - 0.6)], color=MEAN, fill=tint(MEAN, 0.3), width=0.9)
        c.label((f + 0.4, y - 0.4), f"{at:.2f}", pos="right", color=MEAN, gap=0, tick=True)
