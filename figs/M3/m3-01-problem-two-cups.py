"""M3, Chapter 1, Problems. Two cups, one on its foot and one on its rim."""

# names
import math

from _m3 import CRACK, LINE, arrow, page, rect, says, words
from _m3_01 import turned

from chb.figlib import FILL, FULL, MARK, figure
# end

H = 2.35


@figure("m3-01-problem-two-cups", size=(FULL, H), kind="drawing",
        alt="Two equal cups above one stone floor. Cup A comes down flat on its foot, and 4.0 square centimetres touch. Cup B comes down with the edge of its rim, and 2.0 square millimetres touch.")
def draw(c):
    page(c, FULL, H)
    rect(c, 0.2, 0.75, 13.4, 1.1, colour=None, width=0, fill="#D6D3D1")
    c.segment((0.2, 1.1), (13.4, 1.1), color=LINE, width=1.4)
    outline = [(-0.55, 0), (0.55, 0), (0.62, 0.16), (1.15, 1.0), (1.3, 2.3), (-1.3, 2.3), (-1.15, 1.0), (-0.62, 0.16)]
    rim = [(1.3 * math.cos(t / 20 * math.pi), 2.3 + 0.22 * math.sin(t / 20 * math.pi)) for t in range(41)]
    low = min((turned(0, 0, 152)(u, v) for u, v in outline + rim), key=lambda q: q[1])
    for x, y, angle, name, what in ((2.6, 1.1, 0, "A", ["on the foot:", "4.0 cm² touch"]), (9.6, 1.1 - low[1], 152, "B", ["on the rim:", "2.0 mm² touch"])):
        p = turned(x, y, angle)
        c.path([p(1.1 + 0.62 * math.sin(math.pi * i / 20), 1.85 - 1.15 * i / 20) for i in range(21)], color=LINE, width=4.0, layer=FILL)
        c.path([p(1.1 + 0.62 * math.sin(math.pi * i / 20), 1.85 - 1.15 * i / 20) for i in range(21)], color="#FAFAF9", width=2.2, layer=FILL)
        c.path([p(u, v) for u, v in outline], closed=True, color=LINE, width=1.3, fill="#FAFAF9")
        c.path([p(u, v) for u, v in rim], closed=True, color=LINE, width=1.0, fill="#E7E5E4")
        words(c, x + 2.2 if name == "A" else x + 1.9, 4.0, [rf"\textbf{{{name}}}", *what], pos="right", gap=0)
    arrow(c, 0.75, 4.6, 0.75, 3.4)
    arrow(c, 7.2, 4.6, 7.2, 3.4)
    c.segment((2.05, 1.1), (3.15, 1.1), color=CRACK, width=3.0, layer=MARK)
    c.circle((9.6 + low[0], 1.1), 0.08, fill=CRACK, color=CRACK, width=0.5, layer=MARK)
    says(c, 13.35, 0.3, "invented, both 250 g from 1.0 m")
