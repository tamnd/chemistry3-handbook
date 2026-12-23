"""Q1, Chapter 4, fig:vib-lab-bag-on-bands. The broom on two chairs, the chain of bands, the bag 5 cm above a cushion, and a face with glasses at the side."""

from _q1_04 import GREY, INK, KINETIC, MOST, WALL, math, np, page, text, tint

from chb.figlib import figure

COLOURS = "real"
H = 3.5
WOOD, BAND, CLOTH, SOFT = "#C79A5B", "#C9803A", "#F3EDE0", "#9DB8D2"


def chair(c, x, s):
    """A chair from the side; its back stands on the side s."""
    c.segment((x, 0.5), (x, 7.0), color=WOOD, width=3.2)
    c.segment((x, 3.3), (x + s * 1.65, 3.3), color=WOOD, width=3.2)
    c.segment((x + s * 1.65, 3.3), (x + s * 1.65, 0.5), color=WOOD, width=3.2)


@figure("q1-04-lab-bag-on-bands", size=(MOST, H), kind="apparatus",
        alt="A broom lies across the backs of two chairs. From the middle of its stick hangs a chain of four rubber bands with a small tied bag. The bag hangs 5 centimetres above a cushion on a low table. At the side, away from the "
            "chain, is a face with safety glasses and a watch.")
def lab(c):
    page(c, MOST, H)
    c.segment((0.2, 0.5), (12.4, 0.5), color=GREY, width=1.0)
    chair(c, 2.4, -1)
    chair(c, 8.4, 1)
    c.segment((1.2, 7.15), (9.6, 7.15), color="#B07B3A", width=4.0)
    c.path([(1.2, 7.4), (0.35, 7.62), (0.35, 6.68), (1.2, 6.9)], closed=True, color=INK, fill="#D9B36C", width=0.8)
    for x in (2.4, 8.4):
        c.path([(x - 0.16, 7.32), (x + 0.16, 6.95)], color=WALL, width=1.4)
        c.path([(x + 0.16, 7.32), (x - 0.16, 6.95)], color=WALL, width=1.4)
    x = 5.4
    y = 7.3
    for k in range(4):
        w, h = (0.15, 0.86) if k % 2 == 0 else (0.09, 0.86)
        c.path([(x + w * math.cos(t), y - h / 2 + h / 2 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 50)], closed=True, color=BAND, width=2.0)
        y -= h - 0.12
    bag = [(x - 0.12, y), (x - 0.22, y - 0.25), (x - 0.5, y - 0.6), (x - 0.55, y - 0.95), (x - 0.3, y - 1.18), (x + 0.3, y - 1.18), (x + 0.55, y - 0.95), (x + 0.5, y - 0.6), (x + 0.22, y - 0.25), (x + 0.12, y)]
    c.path(bag, closed=True, color=INK, fill=CLOTH, width=1.0)
    c.segment((x - 0.2, y - 0.2), (x + 0.2, y - 0.2), color=WALL, width=1.6)
    foot = y - 1.18
    text(c, x, y - 0.75, "salt", INK)
    top = foot - 0.75
    c.rounded_rect(x - 1.3, top - 0.55, x + 1.3, top, 0.2, color=INK, fill=SOFT, width=0.9)
    c.segment((x - 1.7, top - 0.62), (x + 1.7, top - 0.62), color=WOOD, width=3.4)
    for s in (-1, 1):
        c.segment((x + s * 1.55, top - 0.62), (x + s * 1.55, 0.5), color=WOOD, width=2.8)
    c.arrow((x + 0.85, top), (x + 0.85, foot), color=KINETIC, width=1.0, both=True)
    text(c, x + 0.85, (top + foot) / 2, "5 cm", KINETIC, "right", gap=3)
    text(c, x, top - 0.28, "cushion", INK)
    text(c, x + 0.3, 5.9, "four bands", BAND, "right", gap=0)
    text(c, x, 1.0, "low table", INK)
    text(c, 5.4, 7.75, "broom, tied to both chairs", INK)
    # the face at the side
    hx, hy = 11.3, 5.2
    c.circle((hx, hy), 0.62, n=70, color=INK, fill="#EBC9A5", width=0.9)
    c.path([(hx - 0.6, hy - 0.02), (hx - 0.76, hy - 0.16), (hx - 0.57, hy - 0.2)], color=INK, fill="#EBC9A5", width=0.9)
    c.rounded_rect(hx - 0.64, hy + 0.03, hx - 0.12, hy + 0.32, 0.08, color="#1D4ED8", fill=tint("#1D4ED8", 0.8), width=1.4)
    c.segment((hx - 0.12, hy + 0.2), (hx + 0.5, hy + 0.22), color="#1D4ED8", width=1.4)
    c.path([(hx - 0.75, 0.5), (hx - 0.7, 3.8), (hx - 0.3, 4.4), (hx + 0.3, 4.4), (hx + 0.7, 3.8), (hx + 0.75, 0.5)], closed=True, color=INK, fill="#CBD5E1", width=0.9)
    c.circle((hx - 0.55, 3.35), 0.24, n=40, color=INK, fill="white", width=0.9)
    c.path([(hx - 0.55, 3.5), (hx - 0.55, 3.35), (hx - 0.45, 3.28)], color=INK, width=0.8)
    text(c, hx, 6.6, "face to the side,", INK)
    text(c, hx, 6.17, "with glasses", INK)
