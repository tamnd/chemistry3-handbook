"""O1, Chapter 13, fig:oxy-chooser. Three alcohols and five helpers, the still picture of interactive/exit-chooser."""

from _o1_13 import HAND, RIGHT, TURNED, WRONG, lines, page, shape, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 2.9
HEADS = (["bromide", "only"], ["acid with", "bromide"], ["tosyl", "chloride"], [r"$\mathrm{PBr_3}$"], [r"$\mathrm{SOCl_2}$"])
ROWS = (("butan-1-ol", (("nothing", WRONG), ("bromide", RIGHT), ("tosylate", RIGHT), ("bromide", RIGHT), ("chloride", RIGHT))),
        ("butan-2-ol-r", (("nothing", WRONG), ("mixed hand", RIGHT), ("hand kept", HAND), ("hand turned", TURNED), ("hand turned", TURNED))),
        ("2-methylpropan-2-ol", (("nothing", WRONG), ("bromide, fast", RIGHT), ("too crowded", WRONG), ("not used", WRONG), ("not used", WRONG))))


@figure("o1-13-exit-chooser", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with three alcohols and five helpers. With bromide only, nothing happens to any of them. An acid with bromide gives the bromide, with a mixed hand for "
            "butan-2-ol and fast for 2-methylpropan-2-ol. Tosyl chloride keeps the hand of butan-2-ol. Phosphorus tribromide and thionyl chloride turn the hand. "
            "The last three are not for the tertiary alcohol.")
def exit_chooser(c):
    page(c, FULL, H)
    x = [4.0 + 2.08 * k for k in range(5)]
    for k, head in enumerate(HEADS):
        lines(c, x[k], 6.7, head)
    c.segment((0.2, 6.1), (13.2, 6.1), color="muted", width=0.8)
    for j, (name, cells) in enumerate(ROWS):
        y = 5.05 - 1.95 * j
        shape(c, name, 1.45, y, bond=0.62)
        for k, (t, ink) in enumerate(cells):
            c.rounded_rect(x[k] - 0.98, y - 0.72, x[k] + 0.98, y + 0.72, 0.08, fill=tint(ink, 0.9), color=None, layer=FILL)
            lines(c, x[k], y, t.replace(", ", ",|").split("|") if "," in t else t.split(" "), ink)
