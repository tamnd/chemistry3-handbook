"""P4, Chapter 4, fig:ste-step-judge. The still picture of interactive/step-judge: eight lines, and which can be one step."""

from _p4_04 import BACK, FORWARD, FULL, GREY, ce, page, tint

from chb.figlib import figure

LINES = (("H + Br2 -> HBr + Br", 1, "two partners"), ("2H2 + O2 -> 2H2O", 0, "three, and three bonds"),
         ("H2 + I2 -> 2HI", 1, "two partners"), ("O3 -> O2 + O", 1, "one"),
         ("4NH3 + 5O2 -> 4NO + 6H2O", 0, "nine partners"), ("NO + O3 -> NO2 + O2", 1, "two partners"),
         ("2N2O5 -> 4NO2 + O2", 0, "five pieces at once"), ("2Br + M -> Br2 + M", 1, "three, M takes energy"))


@figure("p4-04-step-judge", size=(FULL, 2.55), kind="mechanism",
        alt="Eight lines with an arrow in two columns. Five of them have a frame and the word can: H and Br2, H2 and I2, the break of O3, NO and "
            "O3, two Br with M. Three have no frame and the words only a sum: H2 with O2, NH3 with O2, and 2 N2O5.")
def judge(c):
    page(c, FULL, 2.55)
    for i, (line, can, why) in enumerate(LINES):
        x, y = 0.1 + 6.75 * (i // 4), 4.95 - 1.58 * (i % 4)
        color = FORWARD if can else GREY
        if can:
            c.rounded_rect(x, y, x + 6.5, y + 1.35, 0.12, color=FORWARD, width=0.9, fill=tint(FORWARD, 0.95))
        else:
            c.path([(x, y), (x + 6.5, y), (x + 6.5, y + 1.35), (x, y + 1.35)], closed=True, width=0.4, color="muted", dash="dashed")
        c.label((x + 0.2, y + 0.95), ce(line), pos="right", gap=0)
        c.text((x + 0.2, y + 0.37), why, pos="right", gap=0, color="muted")
        c.text((x + 6.3, y + 0.37), "can be a step" if can else "only a sum", pos="left", gap=0, color=color if can else BACK)
