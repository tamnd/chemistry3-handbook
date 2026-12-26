"""F7, Chapter 13, fig:wlp-classes. The 32 crystal classes with both names and what each allows. The signs come from the table that a program made."""

import re

from _f7_13 import INVERSION, RIGHT, STEP, TURN, page, read

from chb.figlib import FULL, figure


@figure("f7-13-thirty-two-classes", size=(FULL, 3.5), kind="drawing",
        alt="A table of the 32 crystal classes in four blocks of eight. Each row holds the name of Chapter 2, the name of the crystal people, and up to three signs: a violet dot for a centre, two blue flags for a left and a right form, a red arrow for a plus and a minus end, and a green flash for a voltage by pressing. The counts are 11, 11, 10 and 20.")
def f(c):
    page(c, FULL, 3.5)
    def flash(x, y):
        c.path([(x + 0.07, y + 0.2), (x - 0.1, y - 0.03), (x, y - 0.01), (x - 0.06, y - 0.2), (x + 0.11, y + 0.04), (x + 0.01, y + 0.02)], closed=True, color=None, fill=RIGHT)
    def flags(x, y):
        for s in (1, -1):
            c.path([(x + 0.03 * s, y - 0.13), (x + 0.21 * s, y - 0.13), (x + 0.03 * s, y + 0.17)], closed=True, color=TURN, fill=TURN if s > 0 else "white", width=0.7)
    def centre(x, y):
        c.circle((x, y), 0.08, color=None, fill=INVERSION)
    def ends(x, y):
        c.arrow((x, y - 0.21), (x, y + 0.23), color=STEP, width=1.6)
    rows = read("crystal-classes", "classes")
    many = [0, 0, 0, 0]
    for i, r in enumerate(rows):
        k, j = divmod(i, 8)
        x, y = 0.1 + 3.36 * k, 8.3 - 0.85 * j
        if j % 2 == 0:
            c.rounded_rect(x, y - 0.42, x + 3.2, y + 0.42, 0.08, color=None, fill="#EEF2F7")
        s = r["class"]
        c.label((x + 0.45, y), rf"\mathrm{{{s[0]}_{{{s[1:]}}}}}" if len(s) > 1 else rf"\mathrm{{{s}}}", pos="center", color=TURN)
        name = re.sub(r"-(\d)", r"\\bar{\1}", r["crystal_name"])
        c.label((x + 1.42, y), name, pos="center", size="small")
        for q, (key, draw) in enumerate((("centre", centre), ("only_turns", flags), ("direction", ends), ("voltage", flash))):
            if r[key] == "yes":
                many[q] += 1
                draw(x + (2.15, 2.25, 2.62, 2.95)[q], y)
    assert many == [11, 11, 10, 20] and len(rows) == 32
    c.segment((0.1, 1.75), (13.36, 1.75), color="light", width=0.9)
    for x, y, draw, words in ((0.4, 1.2, centre, "11 have a centre"), (0.4, 0.5, flags, "11 have a left and a right form"), (7.0, 1.2, ends, "10 have a plus end and a minus end"), (7.0, 0.5, flash, "20 can give a voltage")):
        draw(x, y)
        c.text((x + 0.4, y), words, size="small", pos="right")
