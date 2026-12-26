"""F6, Chapter 3, fig:scp-which-principle. Six sentences for chk:scp-which-principle."""

from _f6_03 import FULL, W, canvas, card, figure, say

ASK = ("The dyer buys sulfur by the pound.", "This wine has fire.", "There is salt in the sea.", "The oil is all sulfur: it burns like a torch.",
       "Mercury flies off from the hot stone.", "There is much earth in this stone: it is heavy.")


@figure("f6-03-check-principle", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Six numbered sentences. 1: The dyer buys sulfur by the pound. 2: This wine has fire. 3: There is salt in the sea. 4: The oil is all sulfur: it burns like a torch. "
            "5: Mercury flies off from the hot stone. 6: There is much earth in this stone: it is heavy.")
def six(c):
    canvas(c, FULL, 1.75)
    w = (W - 0.4) / 2
    for k, words in enumerate(ASK):
        x0, y0 = 0.1 + (k % 2) * (w + 0.2), 3.05 - 1.45 * (k // 2)
        card(c, x0, y0, x0 + w, y0 + 1.25)
        say(c, x0 + 0.2, y0 + 0.62, rf"\textbf{{{k + 1}}}", pos="right")
        lines = words.replace(": ", ":|").split("|")
        say(c, x0 + 0.7, y0 + 0.62 + 0.21 * (len(lines) - 1), lines, pos="right")
