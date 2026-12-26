"""I2, Chapter 6, fig:spn-check-cold. Two crystals of one solid of iron(II), one cold and one warm."""

from _i2_06 import HUE, page, panel, say, tint
from chb.figlib import FULL, figure


@figure("i2-06-check-cold-or-warm", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Two cards for one solid of iron(II). A: the iron sits 220 picometres from its neighbours. B: 199 picometres. Under each stand blanks for the spin and for cold or warm.")
def check_cold_or_warm(c):
    page(c, FULL, 1.75)
    for x0, letter, far in ((0.1, "A", 220), (6.8, "B", 199)):
        panel(c, x0, 0.1, x0 + 6.55, 4.3)
        say(c, x0 + 0.35, 3.85, letter, pos="right", bold=True)
        a, b, y = x0 + 0.75, x0 + 0.75 + 0.0105 * far, 2.6
        c.segment((a, y), (b, y), color=HUE["Fe"], width=2.4)
        c.circle((a, y), 0.36, fill=tint(HUE["Fe"], 0.6), color=HUE["Fe"], width=1.2)
        c.circle((b, y), 0.28, fill=tint(HUE["Co"], 0.6), color=HUE["Co"], width=1.2)
        say(c, a, y, "Fe")
        say(c, b, y, "N")
        say(c, (a + b) / 2, 1.7, f"{far} pm", bold=True)
        for y, words in ((2.75, "spin:"), (1.7, "cold or warm:"), (0.65, "single electrons:")):
            say(c, x0 + 3.55, y, words, pos="right", small=True)
            c.segment((x0 + (4.5 if y > 2 else 5.45 if y > 1 else 5.75), y - 0.2), (x0 + 6.3, y - 0.2), color="muted", width=0.9)
