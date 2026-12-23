"""S14, Chapter 12, fig:des-three-views-four-solids. What you see, what the particles do and the formula, for four solids."""

from _s14_12 import KINDS, METALLIC, MOLECULAR, page, table, tint

from _s14_02 import floor
from chb.figlib import FULL, figure


def piece(kind):
    def draw(c, x, y):
        if kind == "metallic":
            c.path([(x - 0.95, y - 0.35), (x + 0.55, y - 0.35), (x + 0.95, y + 0.05), (x - 0.55, y + 0.05)], closed=True, color="#92400E", width=0.9, fill="#D9935B")
            c.path([(x - 0.95, y - 0.35), (x + 0.55, y - 0.35), (x + 0.55, y - 0.55), (x - 0.95, y - 0.55)], closed=True, color="#92400E", width=0.9, fill="#B87333")
            c.path([(x + 0.55, y - 0.55), (x + 0.95, y - 0.15), (x + 0.95, y + 0.05), (x + 0.55, y - 0.35)], closed=True, color="#92400E", width=0.9, fill="#8F5522")
            return
        fill, high, wide = {"molecular": ("#6D5F80", 0.3, 0.72), "ionic": ("#EEF2F7", 0.6, 0.6), "giant": ("#E5E7EB", 0.95, 0.42)}[kind]
        if kind == "giant":
            c.path([(x - wide, y - 0.55), (x + wide, y - 0.55), (x + wide, y + 0.2), (x, y + 0.65), (x - wide, y + 0.2)], closed=True, color="#4B5563", width=0.9,
                   fill=fill)
            c.path([(x - 0.12, y - 0.55), (x - 0.12, y + 0.1), (x, y + 0.65)], color="#9CA3AF", width=0.7)
            c.segment((x - 0.12, y + 0.1), (x + wide, y + 0.2), color="#9CA3AF", width=0.7)
            c.segment((x - 0.12, y + 0.1), (x - wide, y + 0.2), color="#9CA3AF", width=0.7)
            return
        d, y0 = 0.28, y - 0.55
        c.path([(x - wide, y0), (x + wide - d, y0), (x + wide - d, y0 + high), (x - wide, y0 + high)], closed=True, color="#4B5563", width=0.9, fill=fill)
        c.path([(x - wide, y0 + high), (x - wide + d, y0 + high + d), (x + wide, y0 + high + d), (x + wide - d, y0 + high)], closed=True, color="#4B5563",
               width=0.9, fill="#8E80A3" if kind == "molecular" else "white")
        c.path([(x + wide - d, y0), (x + wide, y0 + d), (x + wide, y0 + high + d), (x + wide - d, y0 + high)], closed=True, color="#4B5563", width=0.9,
               fill="#544866" if kind == "molecular" else "#D1D5DB")
    return draw


def patch(kind):
    def draw(c, x, y):
        if kind == "ionic":
            floor(c, x - 0.84, y + 0.56, 3, 4, 0.56, r=(0.32, 0.46))
        elif kind == "metallic":
            c.rounded_rect(x - 1.2, y - 0.8, x + 1.2, y + 0.8, 0.1, color=None, fill=tint(METALLIC, 0.8))
            for i in range(4):
                for j in range(3):
                    u, v = x - 0.9 + 0.6 * i, y - 0.5 + 0.5 * j
                    c.circle((u, v), 0.19, color="white", fill="#BE123C", width=0.4)
                    c.segment((u - 0.09, v), (u + 0.09, v), color="white", width=0.9)
                    c.segment((u, v - 0.09), (u, v + 0.09), color="white", width=0.9)
            for i in range(3):
                for j in range(2):
                    c.circle((x - 0.6 + 0.6 * i, y - 0.24 + 0.5 * j), 0.045, color="#1D4ED8", fill="#1D4ED8", width=0.3)
        elif kind == "giant":
            at = {(i, j): (x - 0.84 + 0.56 * i, y - 0.5 + 0.5 * j) for i in range(4) for j in range(3)}
            for (i, j), p in at.items():
                for q in ((i + 1, j), (i, j + 1)):
                    if q in at:
                        c.segment(p, at[q], color="#4B5563", width=1.6)
                if i in (0, 3):
                    c.segment(p, (p[0] + (0.28 if i else -0.28), p[1]), color="#9CA3AF", width=1.4)
                if j in (0, 2):
                    c.segment(p, (p[0], p[1] + (0.26 if j else -0.26)), color="#9CA3AF", width=1.4)
            for p in at.values():
                c.circle(p, 0.13, color="white", fill="#4B5563", width=0.4)
        else:
            for i in range(3):
                for j in range(2):
                    u, v = x - 0.84 + 0.84 * i, y - 0.38 + 0.76 * j
                    s = 1 if (i + j) % 2 else -1
                    c.segment((u - 0.13, v - 0.13 * s), (u + 0.13, v + 0.13 * s), color=MOLECULAR, width=2.2)
                    for t in (-1, 1):
                        c.circle((u + 0.14 * t, v + 0.14 * s * t), 0.17, color="white", fill=MOLECULAR, width=0.4)
    return draw


@figure("s14-12-three-views-four-solids", size=(FULL, 2.05), kind="three-views",
        alt="Four columns for iodine, table salt, copper and quartz, and three rows. You see a flat dark crystal, a cube, a bar of metal and a pointed crystal. "
            "The particles are pairs of atoms with gaps, plus and minus ions in turn, plus cores in a pool of electrons, and a net without gaps. The formulas are "
            "I2, NaCl, Cu and SiO2.")
def views(c):
    page(c, FULL, 2.05)
    rows = [["you see"] + [piece(k) for k in KINDS], ["particles"] + [patch(k) for k in KINDS],
            ["symbols", r"$\mathrm{I_2}$", r"$\mathrm{NaCl}$", r"$\mathrm{Cu}$", r"$\mathrm{SiO_2}$"]]
    table(c, 0.15, 5.1, [1.96, 2.8, 2.8, 2.8, 2.8], rows, ["", "iodine", "table salt", "copper", "quartz"], [1.7, 2.0, 0.75])
