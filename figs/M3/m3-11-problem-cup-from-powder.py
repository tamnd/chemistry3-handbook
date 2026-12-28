"""M3, Chapter 11, Problems. A cup cut through its middle before and after the heat, at one scale."""

# names
from _m3 import page, says, words
from _m3_11 import cup

from chb.figlib import FULL, figure
# end

H = 2.85


@figure("m3-11-problem-cup-from-powder", size=(FULL, H), kind="drawing",
        alt="Two cups cut through the middle at one scale. Before: 90.0 millimetres wide, 100 millimetres high, wall 4.0 millimetres. After: 76.1 millimetres wide, 84.5 millimetres high, wall 3.4 millimetres.")
def draw(c):
    page(c, FULL, H)
    S = 0.046                                                 # centimetres of the page for a millimetre
    for mid, w, h, wall, head in ((3.6, 90.0, 100.0, 4.0, "pressed powder"), (9.6, 76.1, 84.5, 3.4, "after the heat")):
        y = 1.65
        cup(c, mid, y, w * S, h * S, wall * S, fill="#F3DBBB")
        a = w * S / 2
        words(c, mid, y + 5.1, r"\textbf{" + head + "}")
        c.path([(mid - a, y - 0.25), (mid + a, y - 0.25)], arrow="<->", width=0.9)
        words(c, mid, y - 0.55, f"{w:.1f} mm")
        c.path([(mid + a + 0.3, y), (mid + a + 0.3, y + h * S)], arrow="<->", width=0.9)
        words(c, mid + a + 0.45, y + h * S / 2, "100.0 mm" if h == 100 else f"{h:.1f} mm", pos="right")
        c.path([(mid - 0.55, y + 2.4), (mid - a + wall * S + 0.03, y + 2.4)], arrow="->", width=0.9)
        words(c, mid - 0.5, y + 2.4, ["wall", f"{wall:.1f} mm"], pos="right")
    c.segment((0.8, 1.65), (12.9, 1.65), width=1.0, dash="dotted")
    says(c, 13.35, 0.3, "invented")
