"""F6, Chapter 3, fig:scp-three-colours. Four sentences about one kitchen, for chk:scp-three-colours."""

from _f6_03 import FULL, W, canvas, card, figure, letter, say

ASK = (("a", "The pan stood on the stove for ten minutes."), ("b", "The butter turned brown."), ("c", "The stove was too hot."),
       ("d", "The milk is sour, for it has lumps."))


@figure("f6-03-check-three-colours", size=(FULL, 1.5), aspect="auto", kind="drawing",
        alt="Four boxes with one sentence each and an empty disc for a letter. a: The pan stood on the stove for ten minutes. b: The butter turned brown. c: The stove was too hot. d: The milk is sour, for it has lumps.")
def four(c):
    canvas(c, FULL, 1.5)
    w = (W - 0.4) / 2
    for k, (name, words) in enumerate(ASK):
        x0, y0 = 0.1 + (k % 2) * (w + 0.2), 2.0 - 1.8 * (k // 2)
        card(c, x0, y0, x0 + w, y0 + 1.6)
        say(c, x0 + 0.2, y0 + 1.2, rf"({name})", pos="right")
        letter(c, x0 + w - 0.4, y0 + 1.2, "?")
        say(c, x0 + 0.2, y0 + 0.5, words, pos="right")
