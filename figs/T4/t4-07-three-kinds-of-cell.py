"""T4, Chapter 7: three walls: fibres, mercury, a sheet of plastic."""

from _t4_07 import arrow, CHLORINE_INK, GREY, ion, IONS, page, ROUND, SALT_INK, says, SODA_INK, tint, water, words, WRONG

from chb.figlib import FULL, figure

H = 3.0


@figure("t4-07-three-kinds-of-cell", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three cells side by side. First: a mat of fibres in the middle, salt water seeps through it, below it the words soda with salt in it, asbestos dust. Second: a stream of mercury at the bottom carries sodium into a second vessel, below it mercury gets lost. Third: a thin sheet, only sodium passes, below it needs clean salt water.")
def f(c):
    page(c, FULL, H)
    for k, (name, good, bad) in enumerate((("diaphragm", "a mat of fibres", ["soda with salt in it,", "asbestos dust"]), ("mercury", "a stream of mercury", ["mercury gets lost,", "year after year"]), ("membrane", "a sheet of plastic", ["the salt water must", "be free of calcium"]))):
        x = 0.3 + 4.45 * k
        words(c, x + 1.95, 7.2, name)
        words(c, x + 1.95, 1.75, good)
        words(c, x + 1.95, 0.95, bad, colour=WRONG)
        if k != 1:
            water(c, x, 2.3, x + 1.95, 6.0, CHLORINE_INK, 0.88)
            water(c, x + 1.95, 2.3, x + 3.9, 6.0, SODA_INK, 0.9)
            c.path([(x, 6.5), (x, 2.3), (x + 3.9, 2.3), (x + 3.9, 6.5)], color="ink", width=1.4)
            for xx in (x + 0.3, x + 3.6):
                c.segment((xx, 2.6), (xx, 6.7), color=GREY, width=2.6)
    x = 0.3
    for i in range(16):
        y = 2.35 + 0.23 * i
        c.path([(x + 1.72, y), (x + 1.95, y + 0.16), (x + 2.18, y - 0.02)], color=GREY, width=1.0)
    for y in (3.2, 4.6):
        arrow(c, [(x + 1.2, y), (x + 2.8, y)], colour=SALT_INK)
    words(c, x + 2.85, 5.4, "salt, too", colour=SALT_INK)
    words(c, x + 1.0, 5.4, "chlorine", colour=CHLORINE_INK)
    x = 4.75
    water(c, x, 3.0, x + 1.95, 6.0, CHLORINE_INK, 0.88)
    water(c, x + 2.35, 3.0, x + 3.9, 6.0, SODA_INK, 0.9)
    c.path([(x, 6.5), (x, 2.3), (x + 3.9, 2.3), (x + 3.9, 6.5)], color="ink", width=1.4)
    c.polygon([(x + 1.95, 3.0), (x + 2.35, 3.0), (x + 2.35, 6.5), (x + 1.95, 6.5)], fill=tint(GREY, 0.6), color="ink", width=1.0)
    c.polygon([(x, 2.3), (x + 3.9, 2.3), (x + 3.9, 3.0), (x, 3.0)], fill=tint(GREY, 0.35), color=None)
    arrow(c, [(x + 0.7, 2.65), (x + 3.2, 2.65)], colour="#ffffff", width=1.6)
    c.segment((x + 0.3, 3.6), (x + 0.3, 6.7), color=GREY, width=2.6)
    ion(c, x + 1.1, 3.9, "Na")
    arrow(c, [(x + 1.1, 3.6), (x + 1.1, 3.05)], colour=SALT_INK)
    words(c, x + 1.1, 5.4, "chlorine", colour=CHLORINE_INK)
    words(c, x + 3.1, 5.4, "soda", colour=SODA_INK)
    arrow(c, [(x + 3.1, 3.05), (x + 3.1, 3.65)], colour=SALT_INK)
    x = 9.2
    c.segment((x + 1.95, 2.3), (x + 1.95, 6.0), color=ROUND, width=2.4)
    for y in (3.2, 4.4):
        ion(c, x + 1.3, y, "Na")
        arrow(c, [(x + 1.6, y), (x + 2.7, y)], colour=SALT_INK)
    words(c, x + 1.05, 5.4, "chlorine", colour=CHLORINE_INK)
    words(c, x + 2.9, 5.4, "soda", colour=SODA_INK)
    says(c, 13.3, 0.25, "drawn")
