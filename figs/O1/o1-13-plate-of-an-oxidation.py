"""O1, Chapter 13, fig:oxy-plate-over-time. An invented oxidation on three plates."""

from _o1_13 import page, words

from chb.figlib import FULL, figure

COLOURS = "real"
H = 2.75
LOW, HIGH = 0.30, 0.62                     # invented retention factors of the alcohol and the ketone
TIMES = (("at the start", ((LOW, 1.0),)), ("after 1 hour", ((LOW, 0.6), (HIGH, 0.6))), ("after 3 hours", ((HIGH, 1.0),)))


@figure("o1-13-plate-of-an-oxidation", size=(FULL, H), aspect="auto", kind="apparatus",
        alt="Three plates, each with the lanes S, M and P. S has one low spot and P has one high spot on all plates. Lane M has only the low spot at the start, both spots after one hour, and only "
            "the high spot after three hours.")
def plates(c):
    page(c, FULL, H)
    for k, (said, mixture) in enumerate(TIMES):
        x, y0, y1 = 2.4 + 4.35 * k, 1.35, 6.0
        c.rounded_rect(x - 1.45, 0.95, x + 1.45, 6.4, 0.05, fill="#FBFBF8", color="ink", width=1.0)
        c.segment((x - 1.35, y0), (x + 1.35, y0), color="muted", width=0.7)
        c.segment((x - 1.35, y1), (x + 1.35, y1), color="muted", width=0.7, dash="dashed")
        for dx, lane, spots in ((-0.85, "S", ((LOW, 1.0),)), (0, "M", mixture), (0.85, "P", ((HIGH, 1.0),))):
            words(c, x + dx, 1.14, lane)
            for rf, much in spots:
                c.circle((x + dx, y0 + rf * (y1 - y0)), 0.21 * much ** 0.5, fill="#4B5563", color=None)
        words(c, x, 0.45, said, "accent")
        assert y1 > y0
