"""O2, Chapter 4, fig:gri-problem-rich. Six molecules and ions with one marked atom each."""

from _o2 import page
from _o2_04 import say, sk, tag

from chb.figlib import FULL, figure

H = 2.3


@figure("o2-04-problem-rich-end", size=(FULL, H), kind="structure",
        alt="Six drawings with a ring round one atom. A: carbon in CH3MgBr. B: a hydrogen atom in the ion BH4 minus. C: the carbon atom of CH2 beside a phosphorus atom with a plus. D: carbon in CH3Br. "
            "E: a hydrogen atom in the ion H3O plus. F: the middle carbon atom of acetone.")
def rich(c):
    page(c, FULL, H)
    for k, (kind, x, y) in enumerate((("mg", 2.2, 4.4), ("bh", 6.73, 4.4), ("yl", 11.2, 4.4), ("br", 2.2, 1.4), ("ox", 6.73, 1.4), ("ac", 11.2, 1.4))):
        tag(c, "ABCDEF"[k], x - 1.75, y + 0.9)
        if kind == "mg":
            p = sk(c, "methylmagnesium-bromide", x, y, 0.8, letters=(1,)).atom(1)
        elif kind == "br":
            p = sk(c, "bromomethane", x, y, 0.95, letters=(1,)).atom(1)
        elif kind == "ac":
            p = sk(c, "acetone", x, y, 0.95).atom(2)
        elif kind == "bh":
            p = (x - 0.85, y)
            for q in ((-0.85, 0), (0.85, 0), (0, 0.85), (0, -0.85)):
                c.segment((x + 0.22 * q[0] / 0.85, y + 0.22 * q[1] / 0.85), (x + 0.66 * q[0] / 0.85, y + 0.66 * q[1] / 0.85), color="ink", width=1.1)
                c.label((x + q[0], y + q[1]), r"\mathrm{H}", pos="center")
            c.label((x, y), r"\mathrm{B}", pos="center")
            c.label((x + 0.24, y + 0.26), r"\scriptstyle -", pos="center")
        elif kind == "ox":
            p = (x - 0.78, y - 0.35)
            for q in ((-0.78, -0.35), (0.78, -0.35), (0, 0.85)):
                r = (q[0] ** 2 + q[1] ** 2) ** 0.5
                c.segment((x + 0.22 * q[0] / r, y + 0.22 * q[1] / r), (x + q[0] * (1 - 0.2 / r), y + q[1] * (1 - 0.2 / r)), color="ink", width=1.1)
                c.label((x + q[0], y + q[1]), r"\mathrm{H}", pos="center")
            c.label((x, y), r"\mathrm{O}", pos="center")
            c.label((x + 0.24, y + 0.22), r"\scriptstyle +", pos="center")
        else:
            p = (x - 0.75, y)
            c.segment((x - 0.42, y), (x + 0.3, y), color="ink", width=1.1)
            c.label((x - 0.75, y), r"\mathrm{CH_2}", pos="center")
            for s in (-0.05, 0.05):
                c.circle((x - 0.88 + s, y + 0.27), 0.028, color="ink", fill="ink", width=0.2)
            c.label((x - 0.6, y + 0.3), r"\scriptstyle -", pos="center")
            c.label((x + 0.75, y), r"\mathrm{PPh_3}", pos="center")
            c.label((x + 0.53, y + 0.3), r"\scriptstyle +", pos="center")
        if kind in ("mg", "br"):
            p = (p[0] - 0.17, p[1])     # the ring stands round H3C and not round C
        c.circle(p, {"mg": 0.42, "br": 0.42, "yl": 0.47}.get(kind, 0.27), color="#86198F", width=1.4)
