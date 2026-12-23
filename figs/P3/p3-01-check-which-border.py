"""P3, Chapter 1, fig:zer-check-which-border. A pan of soup with a tight lid on a stove, and two borders."""

from _p3 import GREY, HEAT, STRUT, WORK, page, tint
from _p3_01 import STEEL

from chb.figlib import WIDE, figure

W, H = WIDE + 0.25, 2.35


@figure("p3-01-check-which-border", size=(W, H), kind="drawing",
        alt="A pan with soup and a lid on a stove. Under the lid is a space with vapour and drops. Border A runs around the liquid soup only. Border B runs around the pan with its lid.")
def pan(c):
    page(c, W, H)
    x0, x1, y = 3.0, 8.0, 1.25
    c.polygon([(2.2, 0.55), (8.8, 0.55), (8.8, 0.95), (2.2, 0.95)], fill=tint(GREY, 0.6), color=GREY, width=1.0)
    c.text((8.95, 0.75), STRUT + "stove", pos="right", gap=0, color="mutedtext")
    c.polygon([(x0 + 0.05, y + 0.05), (x1 - 0.05, y + 0.05), (x1 - 0.05, y + 1.55), (x0 + 0.05, y + 1.55)], fill=tint("#B45309", 0.65), color=None)
    c.path([(x0, y + 2.6), (x0, y), (x1, y), (x1, y + 2.6)], color=STEEL, width=2.4)
    c.path([(x1, y + 2.1), (x1 + 0.65, y + 2.1), (x1 + 0.65, y + 1.75), (x1, y + 1.75)], color=STEEL, width=1.6)
    c.path([(x0, y + 2.1), (x0 - 0.65, y + 2.1), (x0 - 0.65, y + 1.75), (x0, y + 1.75)], color=STEEL, width=1.6)
    c.polygon([(x0 - 0.12, y + 2.6), (x1 + 0.12, y + 2.6), (x1 + 0.12, y + 2.78), (x0 - 0.12, y + 2.78)], fill=tint(STEEL, 0.4), color=STEEL, width=1.0)
    c.rounded_rect(5.2, y + 2.78, 5.8, y + 3.05, 0.08, color=STEEL, width=1.0, fill=tint(STEEL, 0.4))
    for x, z in ((3.7, 1.9), (4.4, 2.15), (5.1, 1.95), (5.9, 2.2), (6.6, 1.95), (7.3, 2.15)):
        c.circle((x, y + z), 0.06, color=None, fill=WORK, n=14)
    for x in (3.5, 4.3, 5.6, 6.7, 7.5):
        c.circle((x, y + 2.52), 0.09, color=WORK, width=0.5, fill=tint(WORK, 0.6), n=16)
    c.rounded_rect(x0 + 0.12, y + 0.13, x1 - 0.12, y + 1.66, 0.12, color=WORK, width=1.7, dash="dashed")
    c.text((5.5, y + 0.85), STRUT + "A", color=WORK)
    c.rounded_rect(2.0, y - 0.16, 9.0, y + 3.25, 0.15, color=HEAT, width=1.7, dash="dashed")
    c.text((9.15, y + 2.6), STRUT + "B", pos="right", gap=0, color=HEAT)
    c.text((9.75, y + 1.45), STRUT + "vapour", pos="right", gap=0, color="mutedtext")
    c.path([(9.7, y + 1.45), (7.45, y + 2.12)], color="muted", width=0.6)
