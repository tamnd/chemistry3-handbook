"""A1, Chapter 4, fig:spc-lab-strips. The sheet and the strip of the lab, to copy with one centimetre for each unit."""

from _a1_04 import LINE, STRUT, page
from _a1_04_lines import HA, OH, OX, WATER, A, height

from chb.figlib import FULL, figure

U = 0.4                                                          # one unit in this picture, in centimetres


@figure("a1-04-lab-strips", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Left, a sheet of squared paper, 14 units wide and 13 units high, with a falling line of H3O+ from the upper left and a rising line of OH- to the upper right. They "
            "cross at pH 7. Right, a transparent strip with a corner in the middle, a level arm to each side and a falling arm to each side. The curves pass 0.3 units below the corner.")
def paper(c):
    page(c, FULL, 2.7)
    x0, top = 0.65, 6.0
    for k in range(15):
        c.segment((x0 + U * k, top), (x0 + U * k, top - 13 * U), color="light", width=0.6, layer=0)
    for k in range(14):
        c.segment((x0, top - U * k), (x0 + 14 * U, top - U * k), color="light", width=0.6, layer=0)
    c.segment((x0, top), (x0 + 14 * U, top), color="ink", width=1.2)
    c.segment((x0, top), (x0, top - 13 * U), color="ink", width=1.2)
    for k in (0, 7, 14):
        c.text((x0 + U * k, top + 0.3), str(k), size="small", color="mutedtext")
    for k in (5, 10, 13):
        c.text((x0 - 0.12, top - U * k), f"$-{k}$", size="small", color="mutedtext", pos="left")
    c.segment((x0, top), (x0 + 13 * U, top - 13 * U), color=WATER, width=2.0)
    c.segment((x0 + 14 * U, top), (x0 + U, top - 13 * U), color=WATER, width=2.0)
    c.text((x0 + 4.6 * U, top - 2.6 * U), STRUT + OX, color=WATER)
    c.text((x0 + 9.4 * U, top - 2.6 * U), STRUT + OH, color=WATER)
    c.text((x0 + 7 * U, 0.35), STRUT + "the sheet", color="mutedtext")
    x, y = 10.25, 4.6                                            # the corner of the strip
    c.rounded_rect(x - 7.3 * U, y - 7.3 * U, x + 7.3 * U, y + 1.4 * U, 0.08, fill="#FBEFC9", color="#D9B44A", width=0.9, layer=0)
    for s in (-1, 1):
        c.segment((x, y), (x + 7 * U * s, y - 7 * U), color="muted", width=0.8, dash="dashed")
        c.segment((x, y), (x + 7 * U * s, y), color="muted", width=0.8, dash="dashed")
    for k, ink in ((0, LINE[1]), (1, LINE[3])):
        c.path([(x + U * t / 20, y + U * height((0,), 1, k, t / 20)) for t in range(-140, 141)], color=ink, width=2.2)
    c.circle((x, y), 0.07, n=16, fill="#B45309", color="#B45309", width=0.5)
    for dx, dy, words, ink in ((-5, 0.65, HA, LINE[1]), (5, 0.65, A, LINE[3]), (5.7, -4.2, HA, LINE[1]), (-5.7, -4.2, A, LINE[3])):
        c.text((x + U * dx, y + U * dy), STRUT + words, color=ink)
    c.text((x, y + 0.32), STRUT + "corner", color="#B45309", size="small")
    c.text((x, 1.1), STRUT + "the strip", color="mutedtext")
