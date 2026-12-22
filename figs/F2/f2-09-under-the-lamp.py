"""F2, Chapter 9, fig:tlc-under-the-lamp. A plate in a box with an ultraviolet lamp, and what one sees through the window."""

from _f2_04_glass import eye
from _f2_09_plate import LAMP, oval, page, plate

from chb.figlib import WIDE, figure


@figure("f2-09-under-the-lamp", size=(WIDE, 2.6), kind="apparatus",
        alt="Left: a closed box in section. A lamp under its roof shines down on a plate on the floor. An eye looks through a window that lets green light out and stops the ultraviolet light. Right: the plate as the eye sees it, green with three dark spots in pencil rings.")
def under_the_lamp(c):
    page(c, WIDE, 2.6)
    x, y, w, h = 2.25, 0.95, 4.4, 4.2
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, fill="#ECEAF0", color="ink", width=2.0)
    c.segment((x, y + 2.1), (x, y + 3.4), color="#D9A400", width=4.5)
    c.path([(x + 1.5, y + h - 0.62), (x + 3.9, y + h - 0.62), (x + 3.9, y + h - 0.12), (x + 1.5, y + h - 0.12)], closed=True, fill="white", width=0.9)
    c.path([(x + 1.7, y + h - 0.55), (x + 3.7, y + h - 0.55), (x + 3.7, y + h - 0.35), (x + 1.7, y + h - 0.35)], closed=True, fill=LAMP, color=None)
    for i in range(5):
        u = x + 1.8 + 0.45 * i
        c.arrow((u, y + h - 0.75), (u, y + 0.5), color=LAMP, width=1.2, dash="dashed")
    c.path([(x + 1.5, y + 0.06), (x + 3.9, y + 0.06), (x + 3.9, y + 0.24), (x + 1.5, y + 0.24)], closed=True, fill="#A9DDB0", width=0.8)
    eye(c, (1.1, y + 2.95), angle=0, size=1.0)
    c.arrow((x + 1.75, y + 0.45), (1.55, y + 2.78), color="#2E7D3A", width=1.3)
    c.text((x + 0.1, y + h + 0.3), "lamp, 254 nm", pos="right", gap=0, size="footnotesize", color=LAMP)
    c.text((0.2, y + 1.75), "window", pos="right", gap=0, size="footnotesize")
    c.segment((1.4, y + 1.9), (x - 0.05, y + 2.3), color="muted", width=0.6)
    c.text((x + 2.7, 0.5), "plate", gap=0, size="footnotesize")
    p = plate(c, (7.85, 0.95), 0.0568, w=36, spots=[(9, 36, 1.0), (18, 15, 0.8), (27, 15, 0.8), (27, 36, 1.0)], lanes=(9, 18, 27), names=("1", "2", "3"))
    for q in ((9, 36), (18, 15), (27, 15), (27, 36)):
        oval(c, p(*q), 0.25, 0.22, color="ink", width=0.8)
    c.text((7.85 + 0.0568 * 18, 0.5), "what you see", gap=0, size="footnotesize")
