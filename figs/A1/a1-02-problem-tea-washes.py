"""A1, Chapter 2, fig:sep-tea. The brown colour in four cups from the same leaves."""

from _a1_02 import STRUT, W, page, tint

from chb.figlib import FULL, figure

H = 1.95
COLOURS = "real"                                         # the brown gets paler from cup to cup
CUPS = (62, 24, 9.0, 3.4)
assert all(0.37 < b / a < 0.40 for a, b in zip(CUPS, CUPS[1:]))


@figure("a1-02-problem-tea-washes", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four cups of tea in a row, each paler than the one before. Brown colour in them: 62, 24, 9.0 and 3.4 milligrams.")
def tea(c):
    page(c, FULL, H)
    s = W / 4
    for k, m in enumerate(CUPS):
        x = (k + 0.5) * s
        top, low = 3.55, 1.65
        t = min(0.93, 1 - 0.9 * (m / 62) ** 0.55)
        c.arc((x + 1.0, 2.75), 0.42, -90, 90, color="#475569", width=2.0)
        c.polygon([(x - 0.98, top), (x - 0.62, low), (x + 0.62, low), (x + 0.98, top)], fill="white", color="#475569", width=1.4)
        c.polygon([(x - 0.89, 3.2), (x - 0.62, 1.72), (x + 0.62, 1.72), (x + 0.89, 3.2)], fill=tint("#7A3B10", t), color=None)
        c.text((x, 4.15), STRUT + ("first cup", "second cup", "third cup", "fourth cup")[k], color="mutedtext")
        c.text((x, 1.05), STRUT + (f"\\textbf{{{m} mg}}"))
    c.text((W / 2, 0.35), STRUT + "brown colour in the cup", color="mutedtext")
