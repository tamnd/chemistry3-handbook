"""A3, Chapter 8, fig:ppr-ruler. The start line, two spots and the front with their distances."""

from _a3_08 import FIRST, PAPER, PENCIL, SECOND, WATER, field, oval, page, tint, words

from chb.figlib import FULL, figure

H = 3.4


@figure("a3-08-measure-a-strip", size=(FULL, H), kind="drawing",
        alt="A strip lies on its side over a ruler in millimetres. From the start line at 0 one arrow goes 24 mm to the middle of the blue spot, one 48 mm to the "
            "middle of the ochre spot, and one 60 mm to the front.")
def ruler_strip(c):
    page(c, FULL, H)
    x = lambda mm: 1.9 + 0.155 * mm
    lo, hi = 1.75, 3.55
    field(c, x(-10), lo, x(70), hi, PAPER)
    field(c, x(-10), lo, x(60), hi, tint(WATER, 0.86))
    c.polygon([(x(-10), lo), (x(70), lo), (x(70), hi), (x(-10), hi)], color="ink", width=1.0)
    for mm in (0, 60):
        c.segment((x(mm), lo), (x(mm), hi), color=PENCIL, width=1.3)
    y = (lo + hi) / 2
    oval(c, x(24), y, 0.5, 0.42, FIRST, 0.25)
    oval(c, x(48), y, 0.55, 0.42, SECOND, 0.25, ring=True)
    c.segment((x(-10), 1.3), (x(70), 1.3), color="ink", width=0.9)
    for mm in range(-10, 71):
        c.segment((x(mm), 1.3), (x(mm), 1.3 - (0.3 if mm % 10 == 0 else 0.2 if mm % 5 == 0 else 0.12)), color="ink", width=0.6)
        if mm % 10 == 0 and mm >= 0:
            words(c, x(mm), 0.72, str(mm), "mutedtext")
    words(c, x(70), 0.25, "mm", "mutedtext", "left")
    for k, (mm, ink, t) in enumerate(((24, FIRST, r"$d_\mathrm{s} = 24$"), (48, SECOND, r"$d_\mathrm{s} = 48$"), (60, PENCIL, r"$d_\mathrm{f} = 60$"))):
        z = 4.5 + 1.15 * k
        c.segment((x(mm), hi if k == 2 else y + 0.42), (x(mm), z + 0.15), color=ink, width=0.7, dash="dashed")
        c.arrow((x(0), z), (x(mm), z), color=ink, width=1.3, both=True)
        words(c, x(mm / 2), z + 0.35, t, ink)
    c.segment((x(0), hi), (x(0), 7.0), color=PENCIL, width=0.7, dash="dashed")
    words(c, x(0), 7.55, "start line")
    words(c, x(60), 7.55, "front")
    words(c, x(24) + 0.3, 8.2, "from the start line to the middle of each spot", "mutedtext")
