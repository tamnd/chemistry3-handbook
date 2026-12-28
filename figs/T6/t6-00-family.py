"""T6, How to use this book, fig:t6-family. All vessels of the volume, cut open and not to scale."""

from _t6 import B, MADE, REAL, STEEL, TANK, TUBE, page, panel, rect, tint, words
from _t6_04 import cool
from _t6_12 import bubble
from _vessels import batch, shade, tank, tube

from chb.figlib import FILL, FULL, MAIN, figure

H = 3.6
PW, PH = 3.36, 2.95
GRAIN = "#7C8B6F"
NAMES = (("a batch", "1"), ("a stirred tank", "1"), ("a tube", "1"), ("tanks in a row", "3"), ("a tube with a loop", "3"), ("a slow feed", "3"),
         ("a tank with a cold wall", "4 to 6"), ("a packed bed", "9 to 11"), ("a trickle bed", "11"), ("grains in a circle", "11, 13"), ("a tank with bubbles", "12"), ("a vessel with a lamp", "13"))


def grains(c, x0, y0, x1, y1, r=0.13, colour=GRAIN):
    """Grains row on row between two walls."""
    nx, ny = int((x1 - x0) / (2 * r)), int((y1 - y0) / (1.75 * r))
    for j in range(ny):
        for i in range(nx - j % 2):
            c.circle((x0 + (x1 - x0 - 2 * r * nx) / 2 + r * (2 * i + 1 + j % 2), y0 + r + 1.75 * r * j), r * 0.95, fill=tint(colour, 0.45), color=colour, width=0.7, layer=MAIN)


def pipe(c, pts, width=1.3):
    c.path(pts, color="ink", width=width, arrow="->")


@figure("t6-00-family", size=(FULL, H), aspect="auto", kind="apparatus",
        alt="Twelve small pictures of vessels, cut open and not to scale: a batch, a stirred tank and a tube from Chapter 1; tanks in a row, a tube with a loop and a slow feed from Chapter 3; a tank with a cold wall from Chapters 4 to 6; "
            "a packed bed from Chapters 9 to 11; a trickle bed from Chapter 11; grains that go in a circle between two vessels from Chapters 11 and 13; a tank with bubbles from Chapter 12; a vessel with a lamp from Chapter 13. Stirred tanks are blue and tubes orange.")
def all_vessels(c):
    page(c, FULL, H)
    at = []
    for k, (name, chapter) in enumerate(NAMES):
        x, y = 0.05 + (k % 4) * PW, 6.14 - (k // 4) * (PH + 0.08)
        panel(c, x, y, x + PW - 0.1, y + PH, share=0.97)
        words(c, x + PW / 2 - 0.05, y + 0.62, name)
        words(c, x + PW / 2 - 0.05, y + 0.25, f"Chapter {chapter}" if " " not in chapter and "," not in chapter else f"Chapters {chapter}", colour="mutedtext")
        at.append((x + PW / 2 - 0.05, y + 0.95))
    x, y = at[0]
    batch(c, x, y, w=1.5, h=1.45, left=0.5)
    x, y = at[1]
    tank(c, x, y, w=1.4, h=1.1, reach=0.45, arrows=True)
    x, y = at[2]
    tube(c, x - 0.95, y + 0.9, length=1.9, h=0.5, reach=0.3)
    x, y = at[3]
    lefts = (0.55, 0.32, 0.18)
    for k, left in enumerate(lefts):
        xx, yy = x - 0.95 + 0.95 * k, y + 0.95 - 0.38 * k
        rect(c, xx - 0.36, yy, xx + 0.36, yy + 0.55, colour=None, width=0, fill=shade(left), layer=FILL)
        c.path([(xx - 0.36, yy + 0.72), (xx - 0.36, yy), (xx + 0.36, yy), (xx + 0.36, yy + 0.72)], color=TANK, width=1.8)
        c.segment((xx, yy + 0.18), (xx, yy + 0.85), color="ink", width=1.2)
        c.segment((xx - 0.16, yy + 0.18), (xx + 0.16, yy + 0.18), color="ink", width=2.2)
        if k < 2:
            pipe(c, [(xx + 0.36, yy + 0.45), (xx + 0.75, yy + 0.45), (xx + 0.75, yy + 0.2)], 1.1)
    x, y = at[4]
    tube(c, x - 0.75, y + 0.65, length=1.5, h=0.45, reach=0.55, left=lambda s: 0.6 - 0.35 * s)
    pipe(c, [(x + 1.0, y + 0.65), (x + 1.0, y + 1.45), (x - 1.0, y + 1.45), (x - 1.0, y + 0.72)])
    x, y = at[5]
    batch(c, x, y, w=1.5, h=1.3, level=0.6, left=0.25)
    c.path([(x - 1.35, y + 1.72), (x - 0.5, y + 1.72), (x - 0.5, y + 1.0)], color=B, width=1.6, dash="dashed", arrow="->")
    x, y = at[6]
    rect(c, x - 0.82, y - 0.08, x + 0.82, y + 0.95, colour=STEEL, width=1.0, fill=tint(TANK, 0.8), layer=FILL)
    batch(c, x, y + 0.05, w=1.3, h=1.3, left=0.35, colour=TANK)
    cool(c, (x + 0.9, y + 0.45), (x + 1.55, y + 0.45))
    c.circle((x - 0.35, y + 0.42), 0.12, fill=MADE, color=MADE, width=0.6)
    x, y = at[7]
    grains(c, x - 0.45, y + 0.15, x + 0.45, y + 1.45)
    for s in (-1, 1):
        c.segment((x + 0.47 * s, y), (x + 0.47 * s, y + 1.6), color=TUBE, width=2.2)
    pipe(c, [(x, y + 2.0), (x, y + 1.6)])
    pipe(c, [(x, y + 0.1), (x, y - 0.15)])
    x, y = at[8]
    grains(c, x - 0.45, y + 0.15, x + 0.45, y + 1.4, r=0.18)
    for s in (-1, 1):
        c.segment((x + 0.47 * s, y), (x + 0.47 * s, y + 1.55), color=TUBE, width=2.2)
    for k in range(3):                                   # the liquid falls in drops, the gas goes with it
        c.path([(x - 0.3 + 0.3 * k, y + 1.78), (x - 0.36 + 0.3 * k, y + 1.63), (x - 0.24 + 0.3 * k, y + 1.63)], closed=True, color=TANK, width=0.8, fill=tint(TANK, 0.4))
    pipe(c, [(x + 0.9, y + 1.8), (x + 0.9, y + 1.2)])
    words(c, x + 1.05, y + 0.95, "gas", colour="mutedtext")
    words(c, x - 1.0, y + 1.7, "liquid", colour="mutedtext")
    x, y = at[9]
    for s in (-1, 1):
        xx = x + 0.85 * s
        c.rounded_rect(xx - 0.42, y + 0.2, xx + 0.42, y + 1.5, 0.2, color=REAL, width=1.8, fill="#ffffff")
        for i in range(9):
            c.circle((xx - 0.25 + 0.25 * (i % 3) + 0.05 * (i // 3 % 2), y + 0.42 + 0.36 * (i // 3) + 0.08 * (i % 2)), 0.085, fill=tint(GRAIN, 0.4 if s < 0 else 0.1), color=GRAIN, width=0.7, layer=MAIN)
    pipe(c, [(x - 0.38, y + 1.25), (x + 0.38, y + 1.25)])
    pipe(c, [(x + 0.38, y + 0.45), (x - 0.38, y + 0.45)])
    x, y = at[10]
    t = batch(c, x, y, w=1.6, h=1.45, left=0.35, colour=TANK)
    for u, v, r in ((-0.6, 0.35, 0.07), (0.55, 0.5, 0.09), (-0.5, 0.8, 0.1), (0.35, 0.85, 0.07), (0.6, 0.85, 0.08), (-0.25, 0.65, 0.06), (0.2, 0.2, 0.06), (-0.2, 0.2, 0.07)):
        bubble(c, x + u, y + v, r)
    assert t["top"] > y + 0.95
    x, y = at[11]
    batch(c, x, y, w=1.6, h=1.45, left=0.4, stir=False)
    c.rounded_rect(x - 0.12, y + 0.25, x + 0.12, y + 1.75, 0.1, color="#B45309", width=1.2, fill="#FDE68A", layer=MAIN)
    for s in (-1, 1):
        for v in (0.4, 0.65, 0.9):
            c.segment((x + 0.2 * s, y + v), (x + 0.42 * s, y + v), color="#B45309", width=1.0)


