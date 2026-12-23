"""O1, Chapter 13, fig:oxy-problem-plate. An invented plate with a scale in millimetres."""

from _o1_13 import page, words

from chb.figlib import FULL, figure

COLOURS = "real"
W, H = 0.8 * FULL, 2.9
FRONT, ALCOHOL, ALDEHYDE, WEAK = 60, 15, 39, 5       # mm above the start


@figure("o1-13-problem-read-a-plate", size=(W, H), aspect="auto", kind="apparatus",
        alt="A plate with a scale from 0 at the start to 60 millimetres at the front. Lane 1 has a spot at 15 millimetres and lane 2 a spot at 39. Lane 3 has a small spot at 15, a large one at 39 and a "
            "weak one at 5.")
def read_a_plate(c):
    page(c, W, H)
    x0, x1 = 4.0, 8.6
    Y = lambda mm: 1.3 + mm * 5.0 / 60
    c.rounded_rect(x0, 0.6, x1, 6.85, 0.05, fill="#FBFBF8", color="ink", width=1.0)
    c.segment((x0 + 0.1, Y(0)), (x1 - 0.1, Y(0)), color="muted", width=0.8)
    c.segment((x0 + 0.1, Y(FRONT)), (x1 - 0.1, Y(FRONT)), color="muted", width=0.8, dash="dashed")
    c.segment((3.4, Y(0)), (3.4, Y(FRONT)), color="ink", width=0.9)
    for mm in range(0, 61):
        c.segment((3.4, Y(mm)), (3.4 - (0.26 if mm % 10 == 0 else 0.18 if mm % 5 == 0 else 0.1), Y(mm)), color="ink", width=0.8 if mm % 10 == 0 else 0.5)
        if mm % 10 == 0:
            words(c, 3.05, Y(mm), f"{mm}", pos="left")
    words(c, 1.9, Y(30), "mm", "mutedtext", "left")
    for k, spots in enumerate((((ALCOHOL, 0.26, "#4B5563"),), ((ALDEHYDE, 0.26, "#4B5563"),),
                               ((ALCOHOL, 0.15, "#6B7280"), (ALDEHYDE, 0.24, "#4B5563"), (WEAK, 0.13, "#B8BDC6")))):
        x = x0 + 0.95 + 1.35 * k
        words(c, x, 0.93, f"{k + 1}")
        for mm, r, ink in spots:
            c.circle((x, Y(mm)), r, fill=ink, color=None)
    words(c, x1 + 0.2, Y(FRONT), "front", "mutedtext", "right")
    words(c, x1 + 0.2, Y(0), "start", "mutedtext", "right")
