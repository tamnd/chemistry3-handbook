"""A3, Chapter 8, fig:ppr-three-views. The strip, the molecules at the fibres, and the shares of time."""

from _a3_08 import FIRST, GREY, SECOND, WATER, box, field, page, strip, tint, words

from chb.figlib import FULL, figure

H = 3.0


@figure("a3-08-three-views-paper", size=(FULL, H), kind="three-views",
        alt="Three frames. What you see: a strip with a blue spot low and an ochre spot high. What the particles do: fibres with a layer of water; four of ten blue"
            " molecules float with arrows, eight of ten ochre ones do, and all arrows have the same length. What the symbols say: way = share of time times way of "
            "the front, 24 = 0.40 times 60 and 48 = 0.80 times 60.")
def views(c):
    page(c, FULL, H)
    for (x0, x1), t in zip(((0.1, 3.3), (3.45, 9.0), (9.15, 13.36)), ("what you see", "what the particles do", "what the symbols say"), strict=True):
        box(c, x0, 0.2, x1, 6.85)
        words(c, (x0 + x1) / 2, 7.25, t)
    at = strip(c, 1.3, 1.6, 1.15, 0.075, front=60, spots=((24, FIRST), (48, SECOND)), low=-14, high=66)
    for mm, t in ((0, "start"), (24, "24 mm"), (48, "48 mm"), (60, "60 mm")):
        words(c, 2.0, at(mm), t, pos="right")
    for y, ink, floats, name in ((5.0, SECOND, 8, "eight of ten float"), (1.75, FIRST, 4, "four of ten float")):
        for z in (y - 1.02, y + 1.02):
            field(c, 3.6, z - 0.13, 8.85, z + 0.13, tint(SECOND, 0.55), layer=0)
        words(c, 6.22, y + 1.42 if ink == SECOND else y - 1.42 + 0.1, name, ink)
        for k in range(10):
            x = 3.95 + 0.5 * k
            up = k in ({1, 2, 3, 4, 6, 7, 8, 9} if floats == 8 else {1, 4, 6, 9})
            z = y + (0.45, -0.1, 0.25, -0.35)[k % 4] if up else y + (0.74 if k % 2 else -0.74)
            c.circle((x, z), 0.13, fill=ink if ink == FIRST else tint(ink, 0.75), color=ink, width=1.1)
            if up:
                c.arrow((x + 0.13, z), (x + 0.45, z), color=WATER, width=1.0)
    words(c, 11.25, 5.9, r"$y = p \cdot L$")
    words(c, 11.25, 5.3, "way = share of the", "mutedtext")
    words(c, 11.25, 4.88, "time × way of the front", "mutedtext")
    words(c, 11.25, 3.75, r"$48\ \mathrm{mm} = 0.80 \cdot 60\ \mathrm{mm}$", SECOND)
    words(c, 11.25, 2.95, r"$24\ \mathrm{mm} = 0.40 \cdot 60\ \mathrm{mm}$", FIRST)
    c.segment((9.4, 2.3), (13.1, 2.3), color=tint(GREY, 0.5), width=0.6, dash="dashed")
    words(c, 11.25, 1.6, r"$R_\mathrm{f} = y/L = p$")
    words(c, 11.25, 0.8, "one speed for both")
