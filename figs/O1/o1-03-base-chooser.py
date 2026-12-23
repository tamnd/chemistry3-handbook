"""O1, Chapter 3, fig:whe-base-chooser. Six bases and the proton of ethyne."""

from _o1_03 import RIGHT, WRONG, page, tint, words
from _o1_numbers import PKA, constant

from chb.figlib import FULL, figure
import math

BASES = [("ethanoate", r"$\mathrm{CH_3COO^-}$", "ethanoic acid"), ("ammonia", r"$\mathrm{NH_3}$", "ammonium"), ("hydroxide", r"$\mathrm{OH^-}$", "water"),
         ("ethoxide", r"$\mathrm{CH_3CH_2O^-}$", "ethanol"), ("amide", r"$\mathrm{NH_2^-}$", "ammonia"), ("methanide", r"$\mathrm{CH_3^-}$", "methane")]
P = lambda n: PKA[n][0]
POWER = [round(math.log10(constant("ethyne", a))) for _, _, a in BASES]
assert POWER == [-20, -16, -11, -9, 10, 35]


@figure("o1-03-base-chooser", size=(FULL, 2.7), kind="graph",
        alt="Six bars for the values of the acids of six bases: ethanoate 4.76, ammonia 9.25, hydroxide 14.00, ethoxide 15.9, amide 35, methanide about 60. A line "
            "stands at 25, the value of ethyne. The first four bars end below it, with constants of ten to the power of -20, -16, -11 and -9. The last two pass it, with 10 and 35.")
def chooser(c):
    page(c, FULL, 2.7)
    def at(v):
        return 4.0 + v * 0.112
    top, step = 5.55, 0.85
    words(c, 12.4, 6.4, r"$K$", "mutedtext")
    words(c, 0.2, 6.4, "base", "mutedtext", "right")
    for k, ((name, f, acid), power) in enumerate(zip(BASES, POWER, strict=True)):
        y, v = top - k * step, P(acid)
        col = RIGHT if power > 0 else WRONG
        c.polygon([(at(0), y - 0.2), (at(v), y - 0.2), (at(v), y + 0.2), (at(0), y + 0.2)], fill=tint(col, 0.55), color=col, width=0.7)
        words(c, 0.2, y, name, "ink", "right")
        words(c, 3.85, y, f, "ink", "left")
        words(c, at(v) + 0.12, y, f"${v:.2f}$" if v < 15 else f"${v:.1f}$" if v < 20 else f"${v:.0f}$", "ink", "right")
        words(c, 12.4, y, f"$10^{{{power}}}$", col)
    c.segment((at(25), 0.75), (at(25), 6.1), color="ink", width=1.2, dash="dashed")
    words(c, at(25), 6.4, "ethyne, 25")
    words(c, at(12), 0.35, "too weak", WRONG)
    words(c, at(43), 0.35, "strong enough", RIGHT)
