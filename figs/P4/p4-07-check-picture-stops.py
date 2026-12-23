"""P4, Chapter 7, fig:hit-check-stops. Four cases on the left and four assumptions of the model on the right, to be matched."""

from _p4_07 import FULL, INK, MODEL, READY, ball, card, label, page, tint

from chb.figlib import figure

H = 2.75


@figure("p4-07-check-picture-stops", size=(FULL, H), kind="drawing",
        alt="Left, four cases. 1: an ion and a polar molecule. 2: a reaction that is slower when it is warm. 3: nitrogen monoxide needs its nitrogen side. "
            "4: a pair that stays together for long. Right, four assumptions. A: a ball has no sides. B: nothing pulls before the touch. C: they touch and "
            "part at once. D: warmer is faster.")
def check_picture_stops(c):
    page(c, FULL, H)
    left = ("an ion meets a polar molecule", "the reaction is slower when it is warm", "NO must come with its nitrogen side", "the pair stays together for long")
    right = ("a ball has no sides", "nothing pulls before the touch", "they touch and part at once", "warmer is faster")
    label(c, 3.5, 6.55, "what was seen", INK, "center", size="")
    label(c, 10.35, 6.55, "what the model takes for true", INK, "center", size="")
    for i in range(4):
        y = 5.4 - 1.45 * i
        card(c, 0.35, y - 0.5, 6.65, y + 0.5, color=READY, fill=tint(READY, 0.94))
        label(c, 0.75, y, str(i + 1), READY, "center", size="")
        label(c, 1.2, y, left[i], INK)
        card(c, 7.7, y - 0.5, 13.05, y + 0.5, color=MODEL, fill=tint(MODEL, 0.94))
        label(c, 8.1, y, "ABCD"[i], MODEL, "center", size="")
        label(c, 8.55, y, right[i], INK)
