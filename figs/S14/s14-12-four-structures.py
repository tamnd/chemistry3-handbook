"""S14, Chapter 12, fig:des-four-structures. The four nets of this volume, all from the same side."""

from _s14_12 import COLOUR, KINDS, NETS, badge, page

from chb.figlib import FULL, figure

COLOURS = "real"
WORDS = {"molecular": ("solid carbon", "dioxide"), "ionic": ("table salt", "ions"), "metallic": ("copper", "a metal"), "giant": ("silicon", "one net")}
WORDS["molecular"] = ("carbon dioxide", "small molecules")


@figure("s14-12-four-structures", size=(FULL, 2.0), kind="particles",
        alt="Four small blocks, all seen from the same side. Solid carbon dioxide has fourteen separate molecules of three atoms. Table salt has plus and minus ions "
            "in turn. Copper has equal plus cores packed close. Silicon has atoms that are joined by sticks to four neighbours, so that all are one net.")
def four(c):
    page(c, FULL, 2.0)
    for k, kind in enumerate(KINDS):
        x = 1.75 + 3.33 * k
        NETS[kind](c, x, 3.2, {"molecular": 2.0, "ionic": 1.72, "metallic": 1.8, "giant": 2.0}[kind])
        badge(c, x - 1.35, 0.85, kind)
        c.text((x - 0.95, 1.05), r"\strut " + WORDS[kind][0], pos="right", gap=1, size="footnotesize")
        c.text((x - 0.95, 0.62), r"\strut " + WORDS[kind][1], pos="right", gap=1, size="footnotesize", color=COLOUR[kind])
