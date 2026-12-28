"""T2, How to use this book, fig:t2-how-a-slice-is-drawn. The two drawings of the volume: the slice in three steps, and the stage."""

from _t2 import GREY, HEAT, STILL, WATER, flux, page, slice_, stage, tint, words

from chb.figlib import BACK, FULL, figure

STEPS = [("1", ["mark what differs", "on the two sides"]), ("2", ["cut out a slice,", "one arrow in, one out"]), ("3", ["nothing stays, so the", "line is straight"])]


@figure("t2-00-how-a-slice-is-drawn", size=(FULL, 2.45), kind="drawing",
        alt="Four small drawings. First a layer with a warm side and a cold side. Second the same layer with a thin slice in it, a wavy "
            "red arrow into the slice and one out of it. Third the same with the profile above, a straight line that falls from the warm "
            "side to the cold side. Fourth a stage: a box with a light stream that enters below and leaves above, and a heavy stream that "
            "enters above and leaves below.")
def views(c):
    page(c, FULL, 2.45)
    for k, (n, below) in enumerate(STEPS):
        x, y, w, h = 0.25 + 3.3 * k, 1.75, 2.75, 3.5
        low = y + 0.42 * h
        if k < 2:
            c.polygon([(x, y), (x + w, y), (x + w, low), (x, low)], fill=tint(HEAT, 0.93), color=GREY, width=0.8, layer=BACK)
            up = lambda s: low + 0.12 * h + s * 0.42 * h                                                          # noqa: E731
            for a, s, name, pos in ((x, 1.0, "warm", "right"), (x + w, 0.2, "cold", "left")):
                c.segment((a, low), (a, up(s)), color=GREY, width=0.7)
                c.point((a, up(s)), color=HEAT, r=2.2)
                words(c, a, up(s), name, pos=pos, colour=HEAT)
        if k == 1:
            a, b, m = x + 0.42 * w, x + 0.62 * w, (y + low) / 2
            c.polygon([(a, y), (b, y), (b, low), (a, low)], fill=tint(HEAT, 0.72), color=HEAT, width=1.0)
            flux(c, (x + 0.07 * w, m), (a - 0.04, m), "heat")
            flux(c, (b + 0.04, m), (x + 0.93 * w, m), "heat")
        if k == 2:
            slice_(c, x, y, w, h, "heat", profile=((0, 1), (1, 0.2)))
        c.circle((x + w / 2, 5.75), 0.24, fill="ink", color="ink", width=0.5)
        c.text((x + w / 2, 5.75), n, color="white", gap=0, size="small")
        words(c, x + w / 2, 0.7, below)
    c.segment((10.0, 0.4), (10.0, 5.9), color="light", width=0.8)
    words(c, 11.75, 5.75, "a stage")
    stage(c, 10.75, 2.7, 2.0, 1.4)
    for p, q, ink in (((11.25, 4.95), (11.25, 4.15), STILL), ((11.25, 2.65), (11.25, 1.85), STILL), ((12.25, 1.85), (12.25, 2.65), WATER), ((12.25, 4.15), (12.25, 4.95), WATER)):
        c.arrow(p, q, color=ink, width=1.3)
    words(c, 11.75, 0.7, ["what goes out", "is in agreement"])
