"""P4, Chapter 11, fig:hel-saturate-it. Twenty enzymes at three amounts of S, and their three points on the curve."""

from _p4_11 import FORWARD, FULL, dots, enzyme, frame, full, page

from chb.figlib import figure

AMOUNTS = ((0.25, 4), (1, 10), (4, 16))
assert all(round(20 * full(s)) == n for s, n in AMOUNTS)
ORDER = (3, 11, 16, 8, 0, 14, 19, 5, 9, 17, 2, 12, 7, 18, 4, 10, 1, 15, 6, 13)


@figure("p4-11-saturate-it", size=(FULL, 3.0), kind="drawing",
        alt="Left, three groups of twenty enzymes in two rows of ten. With S at a quarter of the constant four have a guest, at the constant ten, and "
            "at four times the constant sixteen. Right, the curve with three points at 20, 50 and 80 percent.")
def groups(c):
    page(c, FULL, 3.0)
    for i, (s, n) in enumerate(AMOUNTS):
        y = 0.55 + 2.45 * i
        for k in range(20):
            enzyme(c, 0.4 + 0.66 * (k % 10), y + 0.8 * (k // 10), 0.27, "S" if k in ORDER[:n] else "")
        c.label((0.15, y + 1.58), f"[\\mathrm{{S}}] = {s:g}\\,K_\\mathrm{{M}}" if s != 1 else "[\\mathrm{S}] = K_\\mathrm{M}", pos="right", gap=0)
        c.text((6.7, y + 1.58), f"{n} of 20 are full", pos="left", gap=0, color="muted")
    f = frame(c, (0, 5), (0, 100), (8.6, 1.1, 12.2, 6.2))
    f.axes("[\\mathrm{S}]/K_\\mathrm{M}", "\\text{full}", "", "\\%", xticks=range(6), yticks=(0, 20, 50, 80, 100), over=0.25)
    f.curve(lambda s: 100 * full(s), 0, 5, color=FORWARD)
    dots(c, f, [s for s, _ in AMOUNTS], [5 * n for _, n in AMOUNTS], "ink", 2.4)
