"""F2, Chapter 8, fig:dis-keep-both. Two flasks with labels that wait in the hood, loosely covered, until the substance has been weighed."""

from _f2_08 import WATER, tint
from _f2_08_funnel import LIGHT

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch


@figure("f2-08-keep-both", size=(WIDE, 2.1), kind="apparatus",
        alt="Two conical flasks side by side in a hood, each with a watch glass lying loosely on its mouth. The label of the first says: lower layer, first shaking, 14:10. The label of the second says: upper layer, first shaking, 14:10.")
def both(c):
    c.view(-6, 31, -1.2, 14.6)
    c.path([(-6, -0.7), (31, -0.7), (31, 0), (-6, 0)], closed=True, fill=tint("#8A6A2F", 0.7), color="#8A6A2F", width=0.8)
    for x, fill, name in ((0.5, WATER, "lower layer"), (17.0, LIGHT, "upper layer")):
        mouth = ch.glass.conical_flask(c, (x, 0), 250, liquid=110, colour=fill).port("mouth")
        c.path([(mouth[0] + 2.6 * u / 6, mouth[1] - 0.12 + 0.75 * (u / 6) ** 2) for u in range(-6, 7)], width=1.3)
        c.segment((x + 1.6, 7.0), (x + 4.9, 7.4), color="muted", width=0.6)
        c.rounded_rect(x + 4.0, 7.2, x + 12.2, 12.2, 0.2, fill="#FBF6E6", width=0.8)
        for j, words in enumerate((name, "first shaking", "14:10")):
            c.text((x + 4.4, 11.2 - 1.5 * j), words, pos="right", size="footnotesize", gap=0)
