"""I2, Chapter 7, fig:hmp-ninth. Nine electrons on two shelves, and on shelves that have come apart."""

from _i2_07 import AIMS, BETWEEN, RIGHT, WRONG, boxes, page, panel, say
from chb.figlib import FULL, figure


@figure("i2-07-ninth-electron-has-no-equal-place", size=(FULL, 3.0), aspect="auto", kind="energy-profile",
        alt="Left, nine electrons with six equal distances: three pairs below, and above a pair and a single one on two places of the same height. Right, with two long distances: the upper two places have come apart. The pair sits on the lower one, z2, "
            "and the single electron on the higher one, x2 minus y2. The lower three have come apart a little too.")
def ninth(c):
    page(c, FULL, 3.0)
    for x0, title in ((0.1, "six equal distances"), (6.8, "four short, two long")):
        panel(c, x0, 0.1, x0 + 6.55, 7.5)
        say(c, x0 + 3.3, 7.1, title, hue="muted")
    w = 0.85

    def place(x, y, arrows, hue):
        c.segment((x - w / 2, y), (x + w / 2, y), color=hue, width=2.4)
        boxes.spin(c, x, y + 0.36, arrows, height=0.6)
    for k in range(3):
        place(2.35 + 1.05 * k, 1.35, "ud", BETWEEN)
    for k, arrows in enumerate(("ud", "u")):
        place(2.87 + 1.05 * k, 4.6, arrows, AIMS)
    say(c, 3.4, 5.95, "same height: which one gets the pair?", small=True)
    place(8.95, 1.05, "ud", BETWEEN)
    place(10.0, 1.05, "ud", BETWEEN)
    place(9.47, 2.15, "ud", BETWEEN)
    place(9.47, 3.85, "ud", AIMS)
    place(9.47, 5.45, "u", AIMS)
    for y, name, words in ((5.45, "x^2-y^2", "at the four"), (3.85, "z^2", "at the two"), (2.15, "xy", ""), (1.05, "xz,\\ yz", "")):
        c.label((10.65, y), rf"\mathrm{{d}}_{{{name}}}", pos="right", gap=0, color=AIMS if y > 3 else BETWEEN)
        if words:
            say(c, 11.65, y, words, pos="right", small=True)
    c.segment((7.3, 4.65), (8.5, 4.65), color="muted", width=0.8, dash="dashed")
    c.arrow((8.05, 4.65), (8.05, 5.4), color=WRONG, width=1.3)
    c.arrow((7.75, 4.65), (7.75, 3.9), color=RIGHT, width=1.3)
    say(c, 7.75, 3.5, "two down", small=True, hue=RIGHT)
    say(c, 8.05, 5.8, "one up", small=True, hue=WRONG)
