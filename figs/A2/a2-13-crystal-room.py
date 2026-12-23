"""A2, Chapter 13, fig:wrg-crystal-room. The cabinet of an X-ray diffractometer from the front, and the door of the room."""

from _a2_13 import CARBON, FULL, GREY, INFRARED, MASS, PAPER, STEEL, STRUT, figure, page, tint


@figure("a2-13-crystal-room", size=(FULL, 3.1), aspect="auto", kind="apparatus",
        alt="A cabinet with two closed glass doors and a lock between them. Behind the glass stand an X-ray tube on the left, a needle with a crystal "
            "in the middle and a detector on the right, and a line for the beam ends at a small beam stop. Two lamps stand on top. On the right is "
            "the door of the room with a red button beside it.")
def crystal_room(c):
    page(c, FULL, 3.1)
    c.segment((0.1, 0.35), (13.36, 0.35), color="ink", width=1.0)
    c.rounded_rect(0.6, 0.35, 9.2, 6.4, 0.1, color=GREY, width=1.4, fill=tint(GREY, 0.8))
    for x0, x1 in ((0.9, 4.8), (5.0, 8.9)):
        c.rounded_rect(x0, 1.9, x1, 6.1, 0.08, color=GREY, width=1.0, fill=PAPER)
    c.rounded_rect(4.68, 3.0, 5.12, 3.5, 0.04, color="ink", width=1.0, fill=tint(MASS, 0.5))
    c.segment((4.9, 1.75), (4.9, 2.98), color="ink", width=0.7)
    c.text((4.9, 1.55), STRUT + "lock")
    y = 4.55
    c.polygon([(1.2, y - 0.35), (2.7, y - 0.35), (2.7, y - 0.13), (3.05, y - 0.13), (3.05, y + 0.13), (2.7, y + 0.13), (2.7, y + 0.35), (1.2, y + 0.35)], color="ink", width=1.0, fill=STEEL)
    c.text((1.95, y + 0.65), STRUT + "X-ray tube")
    c.segment((3.05, y), (5.85, y), color=INFRARED, width=1.8)
    c.segment((4.35, 2.6), (4.35, y - 0.08), color="ink", width=1.3)
    c.polygon([(4.05, 2.35), (4.62, 2.35), (4.5, 2.75), (4.2, 2.75)], color="ink", width=0.9, fill=STEEL)
    c.polygon([(4.28, y - 0.12), (4.42, y - 0.12), (4.42, y + 0.14), (4.28, y + 0.14)], color="ink", width=0.8, fill=tint(CARBON, 0.4))
    c.text((3.4, 5.75), STRUT + "crystal on a needle")
    c.segment((4.05, 5.52), (4.32, y + 0.22), color="ink", width=0.6)
    c.circle((5.92, y), 0.1, color="ink", fill="ink", width=0.8)
    c.segment((5.95, y - 0.12), (6.0, 3.85), color="ink", width=0.6)
    c.text((6.0, 3.6), STRUT + "beam stop")
    c.polygon([(7.35, 3.3), (7.85, 3.3), (7.85, 5.6), (7.35, 5.6)], color="ink", width=1.0, fill=tint(GREY, 0.4))
    c.text((7.6, 2.95), STRUT + "detector")
    for up in (0.75, 0.4, -0.45, -0.8):
        c.segment((4.45, y), (7.32, y + up), color=INFRARED, width=0.7, dash="dotted")
    c.text((4.9, 0.8), STRUT + "cabinet with doors of glass")
    for x, on in ((1.6, True), (2.3, False)):
        c.circle((x, 6.68), 0.2, color="ink", width=0.9, fill=INFRARED if on else "white")
    c.text((2.7, 6.75), STRUT + "lamps: X-rays, shutter", pos="right", gap=0)
    c.rounded_rect(11.2, 0.35, 13.1, 6.0, 0.05, color="ink", width=1.1, fill="white")
    c.circle((11.5, 3.1), 0.1, color="ink", width=0.9)
    c.text((12.15, 6.35), STRUT + "exit")
    c.rounded_rect(10.2, 2.95, 10.8, 3.55, 0.05, color="ink", width=0.9, fill="#F2C94C")
    c.circle((10.5, 3.25), 0.2, color="ink", width=0.8, fill="#C62828")
    c.text((10.25, 4.4), STRUT + "red")
    c.text((10.25, 4.0), STRUT + "button")
