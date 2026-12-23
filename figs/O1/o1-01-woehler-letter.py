"""O1, Chapter 1, fig:car-letter. A desk in Berlin in 1828 with a dish of crystals and a letter, and the way of the letter to Stockholm. Drawn, not a portrait."""

import numpy as np
from _o1_01 import CENTRE, GREY, OUT, STRUT, page

from chb.figlib import FULL, figure

COLOURS = "real"


def town(c, x, y, houses, spire):
    u = x
    for w, h, colour in houses:
        c.polygon([(u, y), (u + w, y), (u + w, y + h), (u, y + h)], fill=colour, color="ink", width=0.7)
        c.polygon([(u - 0.04, y + h), (u + w + 0.04, y + h), (u + w / 2, y + h + 0.3)], fill="#9A3412", color="ink", width=0.7)
        c.polygon([(u + w / 2 - 0.07, y + h * 0.45), (u + w / 2 + 0.07, y + h * 0.45), (u + w / 2 + 0.07, y + h * 0.75), (u + w / 2 - 0.07, y + h * 0.75)], fill="#FDE68A", color="ink", width=0.4)
        u += w
    c.polygon([(spire - 0.13, y), (spire + 0.13, y), (spire + 0.13, y + 1.05), (spire, y + 1.75), (spire - 0.13, y + 1.05)], fill="#94A3B8", color="ink", width=0.7)


@figure("o1-01-woehler-letter", size=(FULL, 2.5), aspect="auto", kind="story",
        alt="A desk with a glass dish of clear needle crystals, a feather in an ink pot, and a large letter. The letter says: I must tell you that I can make urea without the "
            "use of kidneys. Behind it a sail ship goes from the town of Berlin to the town of Stockholm.")
def letter(c):
    page(c, FULL, 2.5)
    c.polygon([(9.0, 2.75), (13.4, 2.75), (13.4, 3.2), (9.0, 3.2)], fill="#BFDBFE", color=None)
    town(c, 8.35, 3.05, ((0.5, 0.6, "#E7D8B5"), (0.45, 0.85, "#D6C39A"), (0.4, 0.55, "#EADFC5")), 9.9)
    town(c, 11.95, 3.05, ((0.45, 0.65, "#F3D9C0"), (0.45, 0.5, "#E9C9A6"), (0.4, 0.8, "#F3E3CF")), 13.32 - 0.05)
    c.polygon([(10.6, 3.18), (11.4, 3.18), (11.25, 2.98), (10.72, 2.98)], fill="#7C4A21", color="ink", width=0.8)
    c.segment((11.0, 3.18), (11.0, 4.0), width=0.9)
    c.polygon([(11.04, 3.3), (11.04, 3.95), (11.4, 3.3)], fill="white", color="ink", width=0.7)
    c.polygon([(10.96, 3.3), (10.96, 3.8), (10.68, 3.3)], fill="white", color="ink", width=0.7)
    c.text((9.1, 2.45), STRUT + "Berlin")
    c.text((12.6, 2.45), STRUT + "Stockholm")
    xs = np.linspace(9.6, 12.4, 40)
    c.path([(x, 5.0 + 0.55 * np.sin(np.pi * (x - 9.6) / 2.8)) for x in xs], color=OUT, width=1.2)
    c.arrow((12.33, 5.06), (12.47, 4.93), color=OUT, width=1.2)
    c.text((11.0, 5.9), STRUT + "February 1828", color=OUT)
    c.polygon([(0, 0), (13.46, 0), (13.46, 1.5), (0, 1.5)], fill="#B98A5A", color=None)                 # the desk
    c.segment((0, 1.5), (13.46, 1.5), color="#7C4A21", width=1.6)
    c.polygon([(4.0, 0.55), (8.0, 0.35), (8.15, 5.35), (4.25, 5.55)], fill="#FBF6E6", color="ink", width=0.9)            # the letter
    for k, (words, colour) in enumerate((("To J. J. Berzelius", GREY), ("I must tell you", "ink"), ("that I can make urea", "ink"), ("without the use", "ink"), ("of kidneys, either", "ink"), ("man or dog.", "ink"), ("F. Wöhler", GREY))):
        x = 6.12 + (0.5 if k == 6 else 0)
        c.text((x, 5.0 - 0.62 * k), STRUT + (words if colour == GREY else rf"\textit{{{words}}}"), color=colour)
    c.polygon([(0.45, 1.1), (3.45, 1.1), (3.2, 0.5), (0.7, 0.5)], fill="#DDEBF1", color="ink", width=1.0)                  # the dish
    c.polygon([(1.95 + 1.5 * np.cos(u), 1.1 + 0.26 * np.sin(u)) for u in np.linspace(0, 2 * np.pi, 80)], fill="#EAF4F8", color="ink", width=1.0)
    rng = np.random.default_rng(5)
    for _ in range(46):
        u, v, a, s = rng.uniform(-1.05, 1.05), rng.uniform(-0.1, 0.12), rng.uniform(0.2, 2.9), rng.uniform(0.2, 0.42)
        p = np.array((1.95 + u, 1.12 + v))
        d, n = s * np.array((np.cos(a), 0.8 * np.sin(a))), 0.025 * np.array((-np.sin(a), np.cos(a)))
        c.polygon([tuple(p - n), tuple(p + d - n), tuple(p + d * 1.1), tuple(p + d + n), tuple(p + n)], fill="white", color="#64748B", width=0.5)
    c.text((1.95, 2.0), STRUT + "clear crystals", color=CENTRE)
    c.polygon([(1.6, 2.6), (2.4, 2.6), (2.5, 3.0), (2.25, 3.25), (1.75, 3.25), (1.5, 3.0)], fill="#1E293B", color="ink", width=0.8)     # ink pot, on a small shelf
    c.segment((0.5, 2.6), (3.5, 2.6), color="#7C4A21", width=2.4)
    t = np.linspace(0, 1, 30)
    spine = np.column_stack([2.0 + 1.25 * t ** 1.4, 3.2 + 2.3 * t])
    wide = 0.24 * np.clip(np.sin(np.pi * np.clip((t - 0.25) / 0.75, 0, 1)), 0, None) ** 0.7
    c.polygon([(x - w, y + 0.4 * w) for (x, y), w in zip(spine, wide, strict=True)] + [(x + w, y - 0.4 * w) for (x, y), w in reversed(list(zip(spine, wide, strict=True)))], fill="#F1F5F9", color="ink", width=0.7)
    c.path([tuple(p) for p in spine], color="ink", width=0.8)
