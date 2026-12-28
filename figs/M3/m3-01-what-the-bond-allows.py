"""M3, Chapter 1, Section 5. One step to the side in three families."""

# names
import math

from _m3 import CERAMIC, CRACK, GREY, LINE, METAL, POLYMER, arrow, page, says, soft, words

from chb.figlib import FULL, MARK, figure, tint
# end

H = 2.9


@figure("m3-01-what-the-bond-allows", size=(FULL, H), kind="particles",
        alt="Three columns, each before and after one step to the side. The rows of a metal find new neighbours. In a ceramic equal signs come to stand over each other and a crack opens. In a polymer a crumpled chain is pulled out.")
def draw(c):
    page(c, FULL, H)
    s, R, D = 13.4 / 3, 0.21, 0.46
    for k, (name, colour, what) in enumerate((("metal", METAL, "still whole, but bent"), ("ceramic", CERAMIC, "comes apart"), ("polymer", POLYMER, "longer, and it can come back"))):
        m = 0.1 + s * (k + 0.5)
        words(c, m, 7.0, rf"\textbf{{{name}}}", colour=colour)
        words(c, m, 0.95, what)
        if k:
            c.segment((0.1 + s * k, 0.8), (0.1 + s * k, 7.1), color="light", width=0.8)
        for row, y0 in ((0, 4.55), (1, 1.55)):
            if k < 2:
                for j in range(4):
                    for i in range(7):
                        up = row and j > 1
                        x = m - 3 * D + D * i + (D if up else 0) - (D / 2 if row else 0)
                        y = y0 + D * j + (0.45 if up and k else 0)
                        plus = (i + j) % 2
                        c.circle((x, y), R, fill=tint(colour, (0.35 if j > 1 else 0.6) if k == 0 else (0.45 if plus else 0.95)), color=colour, width=0.9)
                        if k:
                            words(c, x, y, "$+$" if plus else "$-$")
                if row:
                    y = y0 + 1.5 * D + (0.22 if k else 0)
                    c.segment((m - 1.95, y), (m + 1.95, y), color=CRACK if k else LINE, width=1.4, dash="solid" if k else "dashed", layer=MARK)
            else:
                if row == 0:
                    pts = soft([(m - 0.8, 5.2), (m - 0.4, 5.9), (m - 0.1, 5.1), (m + 0.25, 4.6), (m - 0.3, 4.65), (m - 0.45, 5.35), (m + 0.1, 6.0), (m + 0.55, 5.6), (m + 0.2, 5.1), (m + 0.65, 4.7), (m + 0.85, 5.3)])
                else:
                    pts = [(m - 1.8 + 3.6 * i / 60, 2.2 + 0.09 * math.sin(0.75 * i)) for i in range(61)]
                c.path(pts, color=POLYMER, width=2.6)
                for p in (pts[0], pts[-1]):
                    c.circle(p, 0.12, fill=POLYMER, color=LINE, width=0.8, layer=MARK)
        if k == 2:
            arrow(c, m - 1.2, 5.25, m - 1.9, 5.25)
            arrow(c, m + 1.2, 5.3, m + 1.9, 5.3)
        else:
            arrow(c, m - 0.6, 6.5, m + 0.6, 6.5)
        c.path([(m, 4.25), (m, 3.85)], arrow="->", color=GREY, width=1.4)
    says(c, 13.35, 0.3, "model, flat")
