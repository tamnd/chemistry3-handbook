"""T3, Chapter 4, fig:svt-one-guide. Ten of the twelve liquids in the six fields of the common list of 2014."""

from _t3 import GREY, page, tint, words
from _t3_04 import FIELDS, LIQUIDS

from chb.figlib import figure


@figure("t3-04-one-guide", size=(5.3, 3.5), kind="drawing",
     alt="Six fields under each other, from recommended to highly hazardous. Recommended: water, ethanol, 2-propanol, 1-butanol, ethyl acetate. Recommended or problematic: acetone. Problematic: toluene, heptane. Problematic or hazardous: dichloromethane. Hazardous: hexane. Highly hazardous: none of the twelve. Outside stand butyl acetate and limonene, not in the list.")
def guide(c):
    page(c, 5.3, 3.5)
    for f, name in FIELDS.items():
        y = 7.55 - 1.0 * (f - 1)
        c.rounded_rect(0.3, y, 13.1, y + 0.9, 0.1, color=GREY, width=0.8, fill=tint(GREY, 0.97 - 0.055 * f))
        words(c, 0.55, y + 0.45, name, pos="right")
        here = [k for k, v in LIQUIDS.items() if v.field == f]
        lines = [", ".join(here[:3]) + ",", ", ".join(here[3:])] if len(here) > 3 else [", ".join(here)] if here else ["none of the twelve"]
        words(c, 5.6, y + 0.45, lines, pos="right", colour="ink" if here else "mutedtext", line=0.38)
    c.rounded_rect(0.3, 0.75, 13.1, 1.65, 0.1, color=GREY, width=0.8, dash="dashed")
    words(c, 0.55, 1.2, "not in the list", pos="right", colour="mutedtext")
    words(c, 5.6, 1.2, ", ".join(k for k, v in LIQUIDS.items() if v.field == 0), pos="right")
    words(c, 13.1, 0.35, "the common list of 2014", pos="left", colour="mutedtext")
