"""S13, Chapter 2, fig:foi-dark-room. The experiment of 1909: particles from the source reach the screen only by way of the
gold. The places follow Figure 1 of geiger1909, and the sizes are not to scale."""

from _s13 import page
from _s13_02 import BACKWAY, FLASH, GOLD, LEAD, NIGHT, person, tube

from chb.figlib import BACK, FULL, figure

COLOURS = "real"


@figure("s13-02-dark-room", size=(FULL, 2.45), kind="drawing",
        alt="A dark room. On a table stand a sheet of gold, a small source and a block of lead. Particles fly from the source to "
            "the gold, and some come back over the lead to a small screen. One person looks at the screen through a "
            "microscope, and a second person writes. A round picture shows what the eye sees: a dark field with five flashes.")
def dark_room(c):
    w, h = FULL, 2.45
    page(c, w, h)
    W, H = 2.54 * w, 2.54 * h
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], fill=NIGHT, color=None, layer=BACK)
    c.polygon([(0.3, 1.45), (9.3, 1.45), (9.3, 1.62), (0.3, 1.62)], fill="#7C5A3A", color=None)
    for x in (0.7, 8.9):
        c.polygon([(x, 0.2), (x + 0.16, 0.2), (x + 0.16, 1.45), (x, 1.45)], fill="#5B4129", color=None)
    c.polygon([(0.75, 1.62), (1.0, 1.62), (1.0, 4.1), (0.75, 4.1)], fill=GOLD, color=None)
    c.polygon([(2.95, 1.62), (3.75, 1.62), (3.75, 3.05), (2.95, 3.05)], fill=LEAD, color="#9CA3AF", width=0.6)
    c.circle((2.62, 2.1), 0.1, fill="#FDE68A", color=None)
    c.segment((2.62, 1.62), (2.62, 2.0), color="#9CA3AF", width=1.2)
    for y in (2.75, 3.1, 3.45):
        c.arrow((2.55, 2.2), (1.06, y), color="#FCA5A5", width=0.8)
    c.arrow((1.06, 3.1), (4.3, 3.4), color="#FDBA74", width=1.3)
    c.arrow((1.06, 3.45), (2.4, 4.75), color="#FDBA74", width=0.8)
    c.arrow((1.06, 2.75), (2.85, 2.8), color="#FDBA74", width=0.8)
    eye = tube(c, 4.42, 3.42, 0, 1.75, 0.2, "#94A3B8")
    c.segment((5.2, 1.62), (5.2, 3.22), color="#94A3B8", width=2.0)
    person(c, eye[0] + 0.62, eye[1], 1.0, reach=(-1.35, -0.45))
    person(c, 9.35, 3.35, 1.0, cloth="#7F5539", hair="#1C1917", reach=(-1.25, -1.45))
    c.polygon([(7.45, 1.64), (8.5, 1.64), (8.65, 1.78), (7.6, 1.78)], fill="#F3F4F6", color=None)
    c.segment((8.02, 1.8), (8.2, 2.15), color="#FDE68A", width=1.2)
    for x in (6.55, 9.45):
        c.polygon([(x - 0.35, 1.2), (x + 0.75, 1.2), (x + 0.75, 1.32), (x - 0.35, 1.32)], fill="#9CA3AF", color=None)
        for u in (-0.2, 0.55):
            c.segment((x + u, 0.2), (x + u, 1.2), color="#9CA3AF", width=1.4)
    q = (11.75, 4.0)
    c.circle(q, 1.32, fill="#0B1220", color="#94A3B8", width=1.0)
    for u, v in ((-0.5, 0.45), (0.35, 0.75), (0.65, -0.2), (-0.15, -0.6), (-0.8, -0.35)):
        c.circle((q[0] + u, q[1] + v), 0.09, fill="#3F6212", color=None)
        c.circle((q[0] + u, q[1] + v), 0.045, fill=FLASH, color=None)
    for p, t in (((0.88, 4.15), "gold"), ((5.2, 3.68), "microscope")):
        c.text(p, t, pos="above", color="white", gap=3)
    c.text((2.62, 1.4), "source", pos="below", color="white", gap=2)
    c.text((3.75, 1.4), "lead", pos="below", color="white", gap=2)
    c.text((4.42, 3.12), "screen", pos="below", color="white", gap=3)
    c.text((q[0], q[1] - 1.35), "what the eye sees", pos="below", color="white", gap=3)
