"""M3, Chapter 12, section 1. Four looks into a bone, from the whole to the plates of mineral."""

# names
from _m3 import CERAMIC, CRACK, GREY, LINE, page, rect, says, soft, words
from _m3_12 import PROTEIN, thread

from chb.figlib import BACK, FILL, FULL, MAIN, MARK, figure, tint
# end

H = 2.85
HEADS = (("the bone", "some centimetres"), ("small tubes", r"about 0.2\,mm wide"), ("threads", r"about 0.1\,\textmu m thick"), ("plates in protein", r"50\,nm long, 1.5 to 4 thick"))


@figure("m3-12-bone-through-scales", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four square windows with arrows from one to the next. First a long bone. Second its wall in a cut: round tubes with rings around a small channel. Third the wall of a tube: bundles of threads that lie in crossing layers. Fourth the inside of a thread: thin warm plates of mineral, one behind the other in rows, in green protein, 50 nanometres long and 1.5 to 4 nanometres thick.")
def looks(c):
    page(c, FULL, H)
    s, y0 = 2.75, 2.35
    for k, (a, b) in enumerate(HEADS):
        x0 = 0.35 + 3.4 * k
        x1, y1 = x0 + s, y0 + 3.6
        words(c, (x0 + x1) / 2, y1 + 0.45, rf"\textbf{{{a}}}")
        words(c, (x0 + x1) / 2, y0 - 0.45, b if k < 3 else r"50\,nm long,", colour="mutedtext")
        if k == 3:
            words(c, (x0 + x1) / 2, y0 - 0.9, r"1.5 to 4\,nm thick", colour="mutedtext")
        xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
        rect(c, x0, y0, x1, y1, colour=LINE, width=1.1, layer=MARK)
        if k:
            c.path([(x0 - 0.6, ym), (x0 - 0.08, ym)], arrow="->", color=GREY, width=1.6)
        if k == 0:
            h = 1.35
            right = [(0.24, -h + 0.45), (0.2, -0.5), (0.2, 0.5), (0.24, h - 0.45), (0.58, h - 0.2), (0.55, h + 0.12), (0.2, h + 0.15), (0.0, h - 0.02)]
            left = [(-u, v) for u, v in reversed(right[:-1])]
            low = [(-0.2, -h - 0.15), (0.0, -h + 0.02), (0.2, -h - 0.15), (0.55, -h - 0.12), (0.58, -h + 0.2)]
            pts = right + left[:4] + left[4:] + [(-0.58, -h + 0.2), (-0.55, -h - 0.12), *low]
            c.path(soft([(xm + u, ym + v) for u, v in pts], closed=True), closed=True, color=CERAMIC, width=1.3, fill=tint(CERAMIC, 0.8), layer=FILL)
            rect(c, xm - 0.14, ym - 0.16, xm + 0.14, ym + 0.16, colour=CRACK, width=1.2, layer=MARK)
        elif k == 1:
            rect(c, x0, y0, x1, y1, colour=None, width=0, fill=tint(CERAMIC, 0.8), layer=BACK)
            for u, v, r in ((0.75, 0.8, 0.62), (2.0, 1.05, 0.62), (0.72, 2.15, 0.6), (1.98, 2.4, 0.64), (0.95, 3.2, 0.36)):
                for q in (1.0, 0.8, 0.6, 0.4):
                    c.circle((x0 + u, y0 + v), r * q, fill=tint(CERAMIC, 0.62 + 0.09 * (q < 0.9) + 0.05 * (q < 0.7)), color=CERAMIC, width=0.7, layer=FILL)
                c.circle((x0 + u, y0 + v), 0.09, fill="#ffffff", color=CERAMIC, width=0.8, layer=MAIN)
        elif k == 2:
            rect(c, x0, y0, x1, y1, colour=None, width=0, fill=tint(PROTEIN, 0.88), layer=BACK)
            for r in range(4):
                a, b = y0 + 0.9 * r, y0 + 0.9 * (r + 1)
                tilt = 0.35 if r % 2 else -0.35
                for j in range(-3, 14):
                    u = x0 + 0.24 * j
                    p, q = (u, a + 0.04), (u + tilt * 1.2, b - 0.04)
                    if min(p[0], q[0]) > x0 + 0.08 and max(p[0], q[0]) < x1 - 0.08:
                        thread(c, *p, *q, wide=0.15, colour=PROTEIN, share=0.62)
                if r:
                    c.segment((x0, a), (x1, a), color=PROTEIN, width=0.6, dash="dotted")
        else:
            rect(c, x0, y0, x1, y1, colour=None, width=0, fill=tint(PROTEIN, 0.78), layer=BACK)
            for i in range(6):
                for j in range(-1, 5):
                    a, b = y0 + 1.0 * j + (0.5 if i % 2 else 0) + 0.08, y0 + 1.0 * j + (0.5 if i % 2 else 0) + 0.92
                    a, b = max(a, y0), min(b, y1)
                    if b - a > 0.08:
                        rect(c, x0 + 0.18 + 0.44 * i, a, x0 + 0.31 + 0.44 * i, b, colour=CERAMIC, width=0.8, fill=tint(CERAMIC, 0.45), layer=FILL)
    says(c, 13.35, 0.3, "drawn; each window looks into the one before it")
