"""B3, Chapter 7, fig:rnp-three-views. Loops for the eye, two attacks for the molecule, 465 of 1431 letters for the paper."""

from _b3 import DNA, EDGE, GREY, RNA, page
from _b3_01 import lines, panel, words
from _b3_07 import BRANCH, INKS, INTRON, arc, curl, phosphate, strip
from chb.figlib import FULL, figure


@figure("b3-07-three-views-splicing", size=(FULL, 2.6), aspect="auto", kind="three-views",
        alt="Three panels. Under a microscope a thread with two loops lies in a round field. In the molecule two phosphates between boxes are attacked by OH groups along bent arrows. On paper a strip of 1431 letters stands above one of 465.")
def three_views(c):
    page(c, FULL, 2.6)
    for k, title in enumerate(("for the eye", "the molecule", "on paper")):
        panel(c, 0.1 + 4.5 * k, 0.15, 4.45 + 4.5 * k, 6.45, GREY, 0.97)
        words(c, 2.28 + 4.5 * k, 6.08, title)
    m, y = 2.28, 3.45
    c.circle((m, y), 1.75, fill="#EEF1F4", color=EDGE, width=1.4)
    way = [(m - 1.45, y - 0.7), (m - 0.95, y - 0.5), *arc(m - 0.8, m - 0.35, y - 0.45, 0.8), *arc(m + 0.1, m + 0.6, y - 0.4, 1.5), (m + 0.9, y - 0.45), (m + 1.4, y - 0.65)]
    c.path(way, color=DNA, width=1.5)
    for a, b in ((-1.0, -0.8), (-0.35, 0.1), (0.6, 0.95)):
        c.segment((m + a, y - 0.58), (m + b, y - 0.54), color=RNA, width=2.6)
    lines(c, m, 1.2, ("a gene on its message,", "in an electron microscope"))
    x = 6.78
    for v, a, b in ((4.8, "exon 1", "intron"), (2.9, "intron", "exon 2")):
        for s, name in ((-1, a), (1, b)):
            ink = INTRON if name == "intron" else INKS[name]
            c.rounded_rect(x + s * 1.25 - 0.72, v - 0.32, x + s * 1.25 + 0.72, v + 0.32, 0.1, fill="white", color=ink, width=1.1)
            words(c, x + s * 1.25, v, name, colour=ink)
        c.segment((x - 0.53, v), (x + 0.53, v), color=EDGE, width=1.3)
        phosphate(c, x, v)
    words(c, x + 0.55, 3.98, "OH of an A", "right", BRANCH)
    curl(c, (x + 0.5, 4.0), (x + 0.02, 4.52), 0.12)
    words(c, x + 0.2, 2.08, "OH of exon 1", "right", BRANCH)
    curl(c, (x + 0.15, 2.2), (x, 2.62), 0.03)
    lines(c, x, 1.2, ("two phosphates change", "one partner each"))
    u = 9.35
    p = strip(c, u, 4.55, 3.85, 0.5, text=False)
    words(c, u, 5.15, "1431 letters", "right")
    strip(c, u, 2.95, 3.85, 0.5, scale=3.85 / 1431, text=False, drop=("intron 1", "intron 2"))
    words(c, u, 3.55, "465 letters", "right")
    assert p["exon 3"][1] < 13.3
    lines(c, 11.28, 1.2, ("three pieces of five,", "in their order"))
