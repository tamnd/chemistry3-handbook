"""E1, Chapter 14, fig:day-house. The house cut open, with fourteen rooms and the thing of each chapter."""

from _e1 import page
from _e1_14 import CLEAR, STEEL, box, orange, say

from chb.figlib import FULL, figure

COLOURS = "real"
W, H = 2.44, 1.98
WALL = "#FBF6EC"


def tube(c, x, y):
    c.path([(x - 0.75, y + 0.05), (x + 0.45, y + 0.12), (x + 0.45, y + 0.48), (x - 0.75, y + 0.55)], closed=True, color="ink", width=0.9, fill="#DCEBFA")
    box(c, x + 0.45, y + 0.13, x + 0.68, y + 0.47, fill="#0F6868")


def bottle(c, x, y, fill, w=0.55, h=0.95):
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.08, color="ink", width=0.9, fill=fill)
    box(c, x - 0.13, y + h, x + 0.13, y + h + 0.18, fill="#374151")


@figure("e1-14-house-of-fourteen-rooms", size=(FULL, 3.45), kind="drawing",
        alt="A house cut open, with a roof and three floors. Upper floor: shampoo 2, teeth 3, medicine 12, labels 13, and one day 14, a table with an orange and a page. "
            "Middle floor: soap 1, baking 7, paint and glue 10, lamps 11, and the sun 4 in a window. Ground floor: stairs, laundry 8, limescale 9, coffee 5 and pans 6.")
def house(c):
    page(c, FULL, 3.45)
    x0 = 0.55
    names = {1: "soap", 2: "shampoo", 3: "teeth", 4: "sun", 5: "coffee", 6: "pans", 7: "baking", 8: "laundry", 9: "limescale", 10: "paint, glue",
             11: "lamps", 12: "medicine", 13: "labels", 14: "one day"}
    at = {n: (x0 + W * k, 0.12 + H * r) for r, row in enumerate(((None, 8, 9, 5, 6), (1, 7, 10, 11, 4), (2, 3, 12, 13, 14))) for k, n in enumerate(row) if n}
    c.path([(0.2, 0.12 + 3 * H), (x0 + 2.5 * W, 8.68), (x0 + 5 * W + 0.35, 0.12 + 3 * H)], closed=True, color="ink", width=1.3, fill="#B4552D")
    say(c, x0 + 2.5 * W, 0.12 + 3 * H + 0.75, "one house, fourteen rooms", "white")
    for n, (x, y) in at.items():
        box(c, x, y, x + W, y + H, fill="#FFF1D6" if n == 14 else WALL, width=1.0)
        c.circle((x + 0.3, y + H - 0.32), 0.23, color=None, fill="#1E3A5F")
        say(c, x + 0.3, y + H - 0.32, str(n), "white")
        say(c, x + 0.62, y + H - 0.32, names[n], pos="right")
    x, y = x0, 0.12
    box(c, x, y, x + W, y + H, fill="#E5E7EB", width=1.0)
    for k in range(5):
        c.path([(x + 0.25 + 0.4 * k, y), (x + 0.25 + 0.4 * k, y + 0.3 * (k + 1)), (x + 0.25 + 0.4 * (k + 1), y + 0.3 * (k + 1)), (x + 0.25 + 0.4 * (k + 1), y)], color="ink", width=0.9, fill="#C9CED6")
    mid = {n: (x + W / 2, y + 0.14) for n, (x, y) in at.items()}
    x, y = mid[1]
    c.rounded_rect(x - 0.6, y, x + 0.6, y + 0.45, 0.14, color="ink", width=0.9, fill="#F3D9E6")
    for u, v, r in ((-0.5, 0.75, 0.16), (-0.1, 0.9, 0.22), (0.35, 0.72, 0.13), (0.6, 0.95, 0.1)):
        c.circle((x + u, y + v), r, color="#0284C7", width=0.8, fill="white")
    x, y = mid[2]
    bottle(c, x - 0.4, y, "#A7D3C8")
    bottle(c, x + 0.4, y, "#E9C6A0")
    x, y = mid[3]
    tube(c, x, y)
    c.segment((x - 0.85, y + 0.85), (x + 0.75, y + 0.85), color="#1D4ED8", width=2.4)
    for k in range(5):
        c.segment((x + 0.25 + 0.11 * k, y + 0.88), (x + 0.25 + 0.11 * k, y + 1.12), color="ink", width=1.0)
    x, y = mid[4]
    box(c, x - 0.75, y + 0.1, x + 0.75, y + 1.25, fill="#CFE8F7")
    c.circle((x, y + 0.72), 0.28, color="#B45309", width=0.9, fill="#F9C846")
    c.segment((x - 0.75, y + 0.3), (x + 0.75, y + 0.3), color="#5C9A4A", width=2.0)
    x, y = mid[5]
    c.path([(x - 0.5, y + 0.9), (x - 0.45, y + 0.02), (x + 0.4, y + 0.02), (x + 0.45, y + 0.9)], closed=True, color="ink", width=1.0, fill="#7A4A2A")
    c.path([(x + 0.44, y + 0.75), (x + 0.8, y + 0.7), (x + 0.8, y + 0.3), (x + 0.42, y + 0.25)], color="ink", width=1.3)
    x, y = mid[6]
    c.path([(x - 0.95, y + 0.75), (x - 0.75, y + 0.35), (x + 0.3, y + 0.35), (x + 0.5, y + 0.75)], closed=True, color="ink", width=1.0, fill=STEEL)
    c.segment((x + 0.45, y + 0.66), (x + 1.02, y + 0.78), color="ink", width=2.8)
    x, y = mid[7]
    c.path([(x - 0.75, y + 0.05), (x + 0.75, y + 0.05), (x + 0.82, y + 0.55), (x + 0.5, y + 0.85), (x, y + 0.95), (x - 0.5, y + 0.85), (x - 0.82, y + 0.55)], closed=True, color="ink", width=1.0, fill="#D9A05B")
    for u, v in ((-0.4, 0.35), (0.1, 0.55), (0.45, 0.3), (-0.05, 0.22)):
        c.circle((x + u, y + v), 0.08, color=None, fill="#F6E3BF")
    x, y = mid[8]
    box(c, x - 0.6, y, x + 0.6, y + 1.2, fill="white")
    c.circle((x, y + 0.52), 0.38, color="ink", width=1.1, fill=CLEAR)
    c.circle((x + 0.4, y + 1.05), 0.05, color=None, fill="ink")
    x, y = mid[9]
    c.path([(x - 0.55, y), (x + 0.45, y), (x + 0.35, y + 0.85), (x - 0.42, y + 0.85)], closed=True, color="ink", width=1.0, fill=STEEL)
    c.path([(x + 0.42, y + 0.35), (x + 0.8, y + 0.7), (x + 0.68, y + 0.78), (x + 0.38, y + 0.6)], closed=True, color="ink", width=0.9, fill=STEEL)
    c.path([(x - 0.4, y + 0.87), (x - 0.4, y + 1.12), (x + 0.32, y + 1.12), (x + 0.32, y + 0.87)], color="ink", width=1.4)
    x, y = mid[10]
    box(c, x - 0.55, y, x + 0.25, y + 0.75, fill="#C9CED6")
    box(c, x - 0.55, y + 0.45, x + 0.25, y + 0.75, fill="#E8B54A")
    c.segment((x + 0.6, y + 0.05), (x + 0.6, y + 0.7), color="ink", width=2.6)
    box(c, x + 0.45, y + 0.7, x + 0.75, y + 1.05, fill="#E8B54A")
    x, y = mid[11]
    c.segment((x - 0.4, y + 1.4), (x - 0.4, y + 1.1), color="ink", width=1.0)
    c.path([(x - 0.8, y + 0.7), (x - 0.55, y + 1.1), (x - 0.25, y + 1.1), (x, y + 0.7)], closed=True, color="ink", width=1.0, fill="#F9E08A")
    c.rounded_rect(x + 0.35, y + 0.05, x + 0.85, y + 0.95, 0.07, color="ink", width=1.0, fill="#1E3A5F")
    x, y = mid[12]
    box(c, x - 0.6, y + 0.05, x + 0.6, y + 1.2, fill="white")
    c.segment((x - 0.2, y + 0.62), (x + 0.2, y + 0.62), color="#0F6868", width=3.2)
    c.segment((x, y + 0.42), (x, y + 0.82), color="#0F6868", width=3.2)
    x, y = mid[13]
    box(c, x - 0.5, y + 0.02, x + 0.5, y + 1.2, fill="#CDE5DF")
    for k in range(4):
        c.segment((x - 0.35, y + 0.25 + 0.22 * k), (x + 0.35 - 0.15 * (k == 0), y + 0.25 + 0.22 * k), color="muted", width=1.1)
    x, y = mid[14]
    c.segment((x - 1.0, y + 0.42), (x + 1.0, y + 0.42), color="#7A4A2A", width=2.8)
    for u in (-0.85, 0.85):
        c.segment((x + u, y - 0.1), (x + u, y + 0.42), color="#7A4A2A", width=2.2)
    orange(c, (x - 0.5, y + 0.74), 0.27)
    c.path([(x, y + 0.47), (x + 0.75, y + 0.47), (x + 0.85, y + 1.15), (x + 0.1, y + 1.15)], closed=True, color="ink", width=0.9, fill="white")
    for k in range(3):
        c.segment((x + 0.16 + 0.03 * k, y + 0.65 + 0.16 * k), (x + 0.65 + 0.03 * k, y + 0.65 + 0.16 * k), color="muted", width=0.8)
