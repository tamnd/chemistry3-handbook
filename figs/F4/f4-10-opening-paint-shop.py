"""F4, Chapter 10, fig:rin-opening. A shelf in a paint shop: a tin of toluene and three bottles of xylene."""

import math

from chb.figlib import FULL, figure

from _f4_ring import COUNT, MARK, PLUS, page, tint

BOTTLES = ((6.3, "o", COUNT), (8.9, "m", MARK), (11.5, "p", PLUS))


def tin(c, x, w, y0, y1):
    """A round tin with a handle."""
    def rim(y, a, b):
        return [(x + w / 2 * math.cos(math.radians(t)), y + 0.26 * math.sin(math.radians(t))) for t in range(a, b, 6)]
    c.path([(x + w / 2 * math.cos(math.radians(t)), y1 - 0.2 + 1.25 * math.sin(math.radians(t))) for t in range(0, 181, 5)], color="#94A3B8", width=1.6)
    c.path([(x - w / 2, y1), *rim(y0, 180, 361), (x + w / 2, y1)], closed=True, fill=tint("#64748B", 0.72), color="#475569", width=1.1)
    c.path(rim(y1, 0, 360), closed=True, fill=tint("#64748B", 0.5), color="#475569", width=1.1)
    c.path([(x + 0.42 * w * math.cos(t / 30 * math.pi), y1 + 0.2 * math.sin(t / 30 * math.pi)) for t in range(60)], closed=True,
           fill=tint("#64748B", 0.8), color="#475569", width=0.7)
    side = [(x - w / 2, y1 - 0.7), *rim(y1 - 0.7, 180, 361), (x + w / 2, y0 + 0.6), *reversed(rim(y0 + 0.6, 180, 361))]
    c.path(side, closed=True, fill="white", color="#475569", width=0.8)


@figure("f4-10-opening-paint-shop", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="A shelf. On the left a large metal tin with the label: toluene, thins paint, flammable. On the right three glass "
            "bottles with a clear liquid. Their labels say o-xylene, m-xylene and p-xylene, and each has the formula C8H10.")
def opening_paint_shop(c):
    page(c, FULL, 2.35)
    c.polygon([(0.2, 0.45), (13.26, 0.45), (13.26, 0.72), (0.2, 0.72)], fill=tint("#6B3F1D", 0.55), color="#6B3F1D", width=0.8)
    tin(c, 2.35, 3.1, 1.0, 4.3)
    c.text((2.35, 2.88), "\\textbf{toluene}")
    c.text((2.35, 2.33), "thins paint", color="mutedtext")
    c.text((2.35, 1.83), "flammable", color="#BE123C")
    for x, letter, colour in BOTTLES:
        body = [(x - 0.95, 0.75), (x + 0.95, 0.75), (x + 0.95, 3.6), (x + 0.38, 4.35), (x + 0.38, 4.9), (x - 0.38, 4.9), (x - 0.38, 4.35), (x - 0.95, 3.6)]
        c.polygon(body, fill="white", color="#64748B", width=1.1)
        c.polygon([(x - 0.95, 0.75), (x + 0.95, 0.75), (x + 0.95, 3.35), (x - 0.95, 3.35)], fill=tint("#0369A1", 0.9), color="#64748B", width=0.6)
        c.rounded_rect(x - 0.48, 4.9, x + 0.48, 5.42, 0.07, fill=tint("#334155", 0.3), color="#334155", width=0.9)
        c.polygon([(x - 0.95, 1.3), (x + 0.95, 1.3), (x + 0.95, 2.85), (x - 0.95, 2.85)], fill="white", color=colour, width=1.0)
        c.text((x, 2.4), f"\\textbf{{\\textit{{{letter}}}-xylene}}", color=colour)
        c.label((x, 1.75), r"\mathrm{C_8H_{10}}", pos="center")
