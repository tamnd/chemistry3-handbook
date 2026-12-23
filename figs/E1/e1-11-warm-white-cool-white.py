"""E1, Chapter 11, fig:led-warm-white-cool-white. The same blue chip with much powder and with little."""

from _e1 import page
from _e1_11 import LIGHT, box, cool_led, plot, warm_led, waves, words

from chb.figlib import FULL, figure, tint

KINDS = (("warm white, 2700 K", warm_led, 1.0, 26, "much powder"), ("cool white, 6500 K", cool_led, 0.5, 9, "little powder"))


@figure("e1-11-warm-white-cool-white", size=(FULL, 2.6), kind="spectrum",
        alt="Two halves. Left, warm white: a blue chip under a thick yellow layer with many grains, and a curve with a low blue peak and a high hill in the yellow "
            "and red. Right, cool white: the same chip under a thin layer with few grains, and a curve with a high blue peak and a low hill.")
def warm_cool(c):
    page(c, FULL, 2.6)
    for k, (name, light, thick, n, note) in enumerate(KINDS):
        x = 0.4 + 6.75 * k
        words(c, x + 3.0, 6.1, name)
        box(c, x, 2.05, x + 1.9, 2.3, fill="#A1A1AA")
        box(c, x + 0.1, 2.3, x + 1.8, 2.75 + thick, fill="#FEF3C7", color=LIGHT["yellow"])
        box(c, x + 0.6, 2.3, x + 1.3, 2.55, fill=tint(LIGHT["blue"], 0.45), color=LIGHT["blue"])
        for i in range(n):
            c.circle((x + 0.22 + 1.46 * ((i * 0.618) % 1), 2.72 + (thick - 0.12) * (i + 0.5) / n), 0.06, fill=LIGHT["yellow"], color=None)
        words(c, x + 0.95, 1.5, note.split())
        plot(c, x + 2.4, 1.75, 3.5, 3.6, light, width=1.6)
        waves(c, x + 2.4, 1.75, 3.5)
