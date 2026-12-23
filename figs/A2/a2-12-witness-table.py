"""A2, Chapter 12, fig:hnd-witnesses. Eight experiments, and whether anything in them has a hand."""

from _a2_12 import FULL, GREY, RIGHT, WIDE, cross, figure, hook, page, sign, tint, words

ROWS = (("mass", "mass spectrum", "a mass", False), ("infrared", "infrared spectrum", "a wavenumber", False),
        ("carbon", "carbon spectrum", "a shift", False), ("proton", "proton spectrum", "a shift", False),
        (None, "boiling point", "a temperature", False), (None, "angle of turned light", "an angle to a side", True),
        (None, "proton spectrum with a helper", "two areas", True), (None, "column filled with a hand", "two times", True))


@figure("a2-12-witness-table", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A table of eight experiments. Mass spectrum, infrared spectrum, carbon spectrum, proton spectrum and boiling point: nothing has a hand, and the two hands give "
            "the same reading. Angle of turned light, proton spectrum with a helper and column filled with a hand: something has a hand, and the readings differ.")
def table(c):
    page(c, FULL, 3.0)
    top, h, cols = 6.65, 0.73, (0.75, 5.55, 9.3, 12.15)
    for x, a, b, side in ((cols[0], "experiment", "", "right"), (cols[1], "what it", "reads", "right"), (cols[2], "does anything", "have a hand?", "center"),
                          (cols[3], "two different", "readings?", "center")):
        for j, t in enumerate((a, b)):
            if t:
                words(c, x, top + 0.62 - 0.4 * j - (0.2 if not b else 0), t, "mutedtext", pos=side)
    c.segment((0, top), (WIDE, top), color="ink", width=0.9)
    for k, (who, name, reads, has) in enumerate(ROWS):
        y = top - h * (k + 0.5)
        if has:
            c.path([(0, y - h / 2), (WIDE, y - h / 2), (WIDE, y + h / 2), (0, y + h / 2)], closed=True, fill=tint(RIGHT, 0.88), color=None, layer=0)
        if who:
            sign(c, who, 0.35, y, 0.19)
        words(c, cols[0], y, name, pos="right")
        words(c, cols[1], y, reads, pos="right")
        for x in cols[2:]:
            (hook if has else cross)(c, x - 0.45, y, 0.17, **({} if has else {"colour": GREY}))
            words(c, x + 0.1, y, "yes" if has else "no", pos="right", colour=RIGHT if has else "mutedtext")
        c.segment((0, y - h / 2), (WIDE, y - h / 2), color="light", width=0.6)
