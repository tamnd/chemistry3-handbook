"""O1, Chapter 1, fig:car-summary. The four reasons of the chapter in four small pictures."""

import numpy as np
from _o1_01 import CENTRE, IN, OUT, SINGLE, STRUT, WRONG, alkanes, page, read, skeleton, zigzag

from chb.figlib import FULL, figure, tint

HEAD = (("It holds on to itself", CENTRE), ("It branches", IN), ("It burns, and it lasts", WRONG), ("It does not remember", OUT))
FEET = (f"C-C: {SINGLE['C']:.0f} kJ/mol", f"20 carbons: {alkanes(20):,} forms", "deep valley, high hill", "one urea, two sources")
assert alkanes(20) == 366_319


@figure("o1-01-summary-why-carbon", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Four panels. It holds on to itself: a long chain of carbon atoms, C-C 331 kJ/mol. It branches: the five hexanes, and 20 carbons have 366,319 forms. "
            "It burns, and it lasts: a hill between a high shelf and a deep valley. It does not remember: arrows from a kidney and from a factory to one molecule of urea.")
def summary(c):
    page(c, FULL, 2.95)
    w, h = 6.55, 3.6
    for k, ((head, colour), foot) in enumerate(zip(HEAD, FEET, strict=True)):
        x, y = 0.1 + (w + 0.16) * (k % 2), 3.82 - (h + 0.12) * (k // 2)
        m = x + w / 2
        c.rounded_rect(x, y, x + w, y + h, 0.15, fill=tint(colour, 0.94), color=colour, width=1.0)
        c.text((m, y + h - 0.38), rf"\strut\textbf{{{k + 1}\enspace {head}}}", color=colour)
        c.text((m, y + 0.35), STRUT + foot, color="mutedtext")
        if k == 0:
            at = zigzag((m - 2.55, y + 1.65), 10, 0.65)
            for p, q in zip(at, at[1:], strict=False):
                c.segment(p, q, color="#374151", width=2.0)
            for p in at:
                c.circle(p, 0.15, n=30, fill="#4B5563", color="#1E293B", width=0.6)
        elif k == 1:
            for j, name in enumerate(("hexane", "2-methylpentane", "3-methylpentane", "2-3-dimethylbutane", "2-2-dimethylbutane")):
                skeleton(c, read(name), (x + 0.95 + 1.16 * j, y + 1.75) if j != 0 else (x + 0.85, y + 1.75), 0.29)
        elif k == 2:
            t = np.linspace(0, 1, 90)
            hill = 1.85 + 0.85 * np.exp(-((t - 0.42) / 0.09) ** 2) - 0.95 / (1 + np.exp(-(t - 0.55) / 0.035))
            c.path([(x + 0.7 + 5.1 * u, y + v) for u, v in zip(t, hill, strict=True)], color=colour, width=1.6)
            c.circle((x + 1.35, y + 1.97), 0.12, n=30, fill="#DCC24A", color="ink", width=0.7)
            c.text((x + 1.45, y + 1.5), STRUT + "oil and air")
            c.text((x + 5.0, y + 1.3), STRUT + "end")
        else:
            skeleton(c, read("urea"), (m, y + 1.7), 0.72)
            for s, words in ((-1, "kidney"), (1, "factory")):
                c.arrow((m + s * 1.95, y + 1.7), (m + s * 1.25, y + 1.7), width=1.2)
                c.text((m + s * 2.55, y + 1.7), STRUT + words)
