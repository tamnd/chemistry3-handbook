"""E1, Chapter 3, fig:tee-hole. From sound enamel to a hole in the dentine, in four pictures with one border."""

from _e1 import page, tint
from _e1_03 import ACID, DENTINE, ENAMEL, STRUT, block

from chb.figlib import FULL, figure


@figure("e1-03-hole-story", size=(FULL, 2.0), kind="drawing",
        alt="Four cuts through enamel and dentine. The first is sound. The second has a white spot with pores under a closed surface. A dashed line follows, the border. In the "
            "third the surface has broken in. In the fourth the hole reaches wide into the dentine.")
def story(c):
    page(c, FULL, 2.0)
    xs = (0.25, 3.35, 7.05, 10.15)
    for k, (x, a, b) in enumerate(zip(xs, ("sound", "white spot", "broken in", "in the dentine"), ("", "can come back", "stays", "goes faster"))):
        w, m = 2.95, x + 1.475
        block(c, x, 1.0, x + w, 2.5, "", DENTINE, 0.62)
        block(c, x, 2.5, x + w, 4.1, "", ENAMEL, 0.7)
        if k == 1:
            c.path([(m - 0.75, 3.8), (m + 0.75, 3.8), (m + 0.5, 3.1), (m, 2.85), (m - 0.5, 3.1)], closed=True, color=None, fill="white")
            for i in range(5):
                for j in range(3):
                    if abs(i - 2) + j < 4 and not (j == 2 and abs(i - 2) > 1):
                        c.circle((m - 0.5 + 0.25 * i, 3.65 - 0.26 * j), 0.06, color=ENAMEL, fill=tint(ENAMEL, 0.7), width=0.5)
        if k >= 2:
            low = 3.0 if k == 2 else 2.45
            c.path([(m - 0.55, 4.16), (m - 0.35, 3.5), (m - 0.15, low), (m + 0.15, low), (m + 0.35, 3.5), (m + 0.55, 4.16)], closed=True, color=None, fill="white")
            c.path([(m - 0.53, 4.1), (m - 0.35, 3.5), (m - 0.15, low), *([(m + 0.15, low)] if k == 2 else [])], color=ENAMEL, width=0.8)
            c.path([(m + 0.15, low), (m + 0.35, 3.5), (m + 0.53, 4.1)], color=ENAMEL, width=0.8)
        if k == 3:
            c.path([(m - 0.15, 2.5), (m - 0.95, 2.4), (m - 0.75, 1.9), (m, 1.6), (m + 0.75, 1.9), (m + 0.95, 2.4), (m + 0.15, 2.5)], closed=True, color=DENTINE, width=0.8,
                   fill="white")
            c.segment((m - 0.14, 2.5), (m + 0.14, 2.5), color="white", width=1.6)
        c.text((m, 4.5), STRUT + f"{k + 1}  {a}")
        c.text((m, 0.55), STRUT + b, color="mutedtext")
    c.text((1.72, 3.3), STRUT + "enamel")
    c.text((1.72, 1.75), STRUT + "dentine")
    c.path([(6.68, 0.3), (6.68, 4.8)], color=ACID, width=1.6, dash="dashed")
