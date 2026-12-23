"""O1, Chapter 9, fig:eli-map. The share of alkene for five bromides and three kinds of partner."""

from _o1_09 import GO, page, put_sk, tint, words
from _o1_09_map import BROMIDES, MAP, PARTNERS

from chb.figlib import FULL, figure



@figure("o1-09-share-map", size=(FULL, 3.3), kind="phase-map",
        alt="A table with five bromides and three kinds of partner. Bromomethane: 0 in every column, because no hydrogen atom stands next door. Bromoethane: no number, no number, 1. "
            "1-Bromo-2-methylpropane: no number, no number, 60. 2-Bromopropane: no number, 5, 79. 2-Bromo-2-methylpropane: no number, 19, 91. The numbers are percent of alkene.")
def share_map(c):
    page(c, FULL, 3.3)
    x0, w, top, h = 3.0, 3.42, 7.25, 1.4
    for j, (a, b) in enumerate(PARTNERS):
        words(c, x0 + w * (j + 0.5), top + 0.72, a)
        words(c, x0 + w * (j + 0.5), top + 0.27, b)
    for i, name in enumerate(BROMIDES):
        y = top - h * (i + 0.5)
        put_sk(c, name, 0.55, y, 0.6)
        for j, (what, note, how) in enumerate(MAP[name]):
            x = x0 + w * j
            a, b, p, q = x + 0.07, x + w - 0.07, y - h / 2 + 0.07, y + h / 2 - 0.07
            if how == "open":
                c.rounded_rect(a, p, b, q, 0.1, fill="white", color="muted", width=0.8, dash="dashed")
                words(c, x + w / 2, y, "no number", "mutedtext")
            else:
                k = float(what) / 100
                c.rounded_rect(a, p, b, q, 0.1, fill="#F6F3FC" if how == "structure" else tint(GO, 0.86 - 0.5 * k), color=GO, width=0.6 if how == "structure" else 1.1)
                c.text((x + w / 2, y + 0.2), r"$%s\,\%%$" % what)
                words(c, x + w / 2, y - 0.28, note)
