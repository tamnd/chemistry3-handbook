"""F6, Chapter 3, fig:scp-fire-argument. Four true findings for chk:scp-fire-argument."""

from _f6_03 import FULL, W, canvas, card, figure, say

ASK = (("A", ["Green wood gives smoke,", "water, flame and ash."]), ("B", ["Gold stays gold.", "Blood gives five things."]),
       ("C", ["An open fire and a closed one give", "two different lists for one wood."]), ("D", ["Glass is made of two bodies.", "No fire parts it again."]))


@figure("f6-03-check-fire-argument", size=(FULL, 1.65), aspect="auto", kind="drawing",
        alt="Four boxes. A: Green wood gives smoke, water, flame and ash. B: Gold stays gold, blood gives five things. C: An open fire and a closed one give two different lists for one wood. "
            "D: Glass is made of two bodies, and no fire parts it again.")
def four(c):
    canvas(c, FULL, 1.65)
    w = (W - 0.4) / 2
    for k, (name, words) in enumerate(ASK):
        x0, y0 = 0.1 + (k % 2) * (w + 0.2), 2.15 - 2.0 * (k // 2)
        card(c, x0, y0, x0 + w, y0 + 1.8)
        say(c, x0 + 0.3, y0 + 1.12, r"\textbf{" + name + "}", pos="right", size="")
        say(c, x0 + 0.95, y0 + 1.12, words, pos="right", lead=0.46)
