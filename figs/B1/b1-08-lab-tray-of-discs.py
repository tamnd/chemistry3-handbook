"""B1, Chapter 8, fig:mmk-lab-tray. The tray with ten discs from above, the finger in the middle, the bowl and the way of a disc."""

import math

from _b1 import page
from _b1_08 import say, scatter
from chb.figlib import FULL, figure

COLOURS = "real"
SCALE = 0.155                                             # cm on the page for 1 cm


def finger(c, x, y, turn, r=0.17, length=1.6):
    """One finger from above; its tip is at (x, y) and it comes from the direction `turn`."""
    a = math.radians(turn)
    u, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    p = [(x + r * u[0] + r * (math.cos(t) * n[0] - math.sin(t) * u[0]), y + r * u[1] + r * (math.cos(t) * n[1] - math.sin(t) * u[1])) for t in [math.pi * k / 14 for k in range(15)]]
    p += [(x + length * u[0] - 1.25 * r * n[0], y + length * u[1] - 1.25 * r * n[1]), (x + length * u[0] + 1.25 * r * n[0], y + length * u[1] + 1.25 * r * n[1])]
    c.polygon(p, fill="#D9A684", color="#8A5A3C", width=0.9)
    q = (x + 1.15 * r * u[0], y + 1.15 * r * u[1])
    c.circle(q, 0.62 * r, n=24, fill="#F0CDB8", color="#B07B5B", width=0.6)


@figure("b1-08-lab-tray-of-discs", size=(FULL, 2.55), kind="apparatus",
        alt="A brown tray from above with ten pale discs of card, and a finger on its middle. An arrow leads from a disc to a round bowl at the right, and a dashed arrow from the bowl back to an empty place on "
            "the tray, with the word helper.")
def draw(c):
    page(c, FULL, 2.55)
    x, y, w, h = 0.6, 0.85, 40 * SCALE * 1.15, 30 * SCALE * 1.1
    c.rounded_rect(x - 0.15, y - 0.15, x + w + 0.15, y + h + 0.15, 0.2, fill="#8B5E34", color="#5B3A1C", width=1.0)
    c.rounded_rect(x, y, x + w, y + h, 0.12, fill="#C89B6A", color="#7A5530", width=0.7)
    middle = (x + w / 2, y + h / 2)
    r = 1.25 * SCALE * 1.12
    hit, back = (x + 0.72 * w, y + 0.66 * h), (x + 0.68 * w, y + 0.17 * h)
    places = scatter(9, x + 0.4, y + 0.4, x + w - 0.4, y + h - 0.4, 0.75, 21, [(*middle, 0.75), (*hit, 0.95), (*back, 0.9), (middle[0], middle[1] - 0.9, 0.5), (middle[0], middle[1] - 1.7, 0.6), (middle[0], middle[1] - 2.3, 0.6), (x + 0.9 * w, y + 0.66 * h, 0.6), (x + 0.9 * w, y + 0.3 * h, 0.7)])
    for p in [*places, hit]:
        c.circle(p, r, n=40, fill="#F5EFDF", color="#A99B78", width=0.8)
    c.circle(back, r, n=40, fill=None, color="#5B3A1C", width=0.9, dash="dashed")
    finger(c, *middle, -90, length=2.45)
    bowl = (11.0, 3.3)
    c.circle(bowl, 1.35, n=90, fill="#DCE6EE", color="#64748B", width=1.2)
    c.circle(bowl, 0.95, n=90, fill="#C3D2DE", color="#94A3B8", width=0.7)
    c.circle((bowl[0] - 0.15, bowl[1] + 0.1), r, n=40, fill="#F5EFDF", color="#A99B78", width=0.8)
    c.arrow((middle[0] + 0.25, middle[1] + 0.2), (hit[0] - 0.3, hit[1] - 0.12), width=1.3)
    c.arrow((hit[0] + 0.3, hit[1]), (bowl[0] - 1.2, bowl[1] + 0.6), width=1.3)
    c.arrow((bowl[0] - 1.2, bowl[1] - 0.6), (back[0] + 0.3, back[1] + 0.05), width=1.2, dash="dashed")
    say(c, (bowl[0], bowl[1] + 1.35), "bowl", "above")
    say(c, (bowl[0], bowl[1] - 1.35), "the helper puts", "below", "mutedtext", gap=4)
    say(c, (bowl[0], bowl[1] - 1.8), "the disc back", "below", "mutedtext", gap=4)
    say(c, (x + w / 2, 0.35), "tray, 40 cm wide, closed eyes", "center", "mutedtext")
