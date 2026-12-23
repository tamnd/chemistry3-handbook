"""P4, Chapter 13, fig:jum-hand-and-stopwatch. Three reactions and three seconds of pouring."""

from _p4_13 import FULL, GREY, UNDER, USED, frame, math, page, tint

from chb.figlib import figure

MIX = 3.0
KS = (0.05, 0.5, 5.0)
GONE = [100 * (1 - math.exp(-k * MIX)) for k in KS]
assert [round(g) for g in GONE[:2]] == [14, 78] and round(GONE[2], 5) == 99.99997


@figure("p4-13-hand-and-stopwatch", size=(FULL, 2.55), kind="graph",
        alt="Three graphs of what is left over ten seconds. The first three seconds are grey, for then you still pour. With 0.05 per second most of the "
            "curve comes after it. With 0.5 per second only a tail is left. With 5 per second nothing is left to see.")
def hand(c):
    page(c, FULL, 2.55)
    for i, (k, gone) in enumerate(zip(KS, ("14 percent", "78 percent", "all of it"), strict=True)):
        x0 = 0.9 + 4.35 * i
        f = frame(c, (0, 10), (0, 100), (x0, 1.0, x0 + 3.05, 4.7))
        c.polygon([f(0, 0), f(MIX, 0), f(MIX, 100), f(0, 100)], fill=tint(GREY, 0.75), color=None, layer=UNDER)
        f.axes("t", "\\mathrm{left}" if i == 0 else "", "s", "\\%", xticks=(0, 3, 6, 9), yticks=(0, 50, 100), over=0.25,
               yticklabels=None if i == 0 else ["", "", ""])
        f.curve(lambda t, k=k: 100 * math.exp(-k * t), 0, MIX, color=USED, width=1.1, dash="dashed", n=300)
        f.curve(lambda t, k=k: 100 * math.exp(-k * t), MIX, 10, color=USED, width=2.4, n=200)
        c.label((x0 + 1.5, 5.95), f"k = {k:g}\\ \\mathrm{{per\\ second}}", pos="center")
        c.text((x0 + 1.5, 5.45), "gone: " + gone, pos="center", color=USED)
    c.text((0.9, 0.12), "grey: you still pour and stir", pos="right", gap=0, color="muted")
