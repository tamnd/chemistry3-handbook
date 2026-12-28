"""E3, Chapter 12, fig:mbc-steps. The five steps of a brewed soy sauce and what each of them gives."""

from _e3_12 import (
    CELL,
    FULL,
    GREY,
    SOY,
    SUGAR,
    arrow,
    cocci,
    figure,
    jar,
    lines,
    page,
    panel,
    scissors,
    smooth,
    tint,
    words,
    yeast,
)


@figure("e3-12-steps-of-soy-sauce", size=(FULL, 2.7), aspect="auto", kind="story",
        alt="Five panels in a row. Heat opens starch and protein. The mould makes enzymes. Salt stops the mould, and the enzymes go "
            "on. In three to six months bacteria and yeast make acid, alcohol and smells. Heat again stops the work and gives a "
            "darker colour.")
def steps_of_soy_sauce(c):
    page(c, FULL, 2.7)
    STEPS = (("1  Heat", ("opens", "starch and", "protein")), ("2  Mould", ("makes", "enzymes")), ("3  Salt", ("stops the", "mould, not", "the enzymes")), ("4  Months", ("acid, then", "alcohol and", "smells")), ("5  Heat again", ("ends the", "work, darker", "colour")))
    for k, (name, says) in enumerate(STEPS):
        a = 0.15 + 2.66 * k
        x = a + 1.2
        panel(c, a, 0.25, a + 2.4, 5.95)
        words(c, x, 6.35, name)
        lines(c, x, 1.25, says)
        if k < 4:
            arrow(c, (a + 2.36, 4.1), (a + 2.74, 4.1), width=1.6)
    def grains(x, y):
        for i, (u, v) in enumerate(((-0.55, 0), (-0.1, -0.12), (0.35, 0.02), (-0.35, 0.4), (0.15, 0.4), (0.6, 0.35))):
            c.circle((x + u, y + v), 0.23, fill=tint(SUGAR, 0.6 if i % 2 else 0.3), color=SUGAR, width=1.0)
    x = 1.35
    grains(x, 3.9)
    for u in (-0.5, 0, 0.5):
        c.path(smooth([(x + u, 2.45), (x + u + 0.12, 2.7), (x + u - 0.1, 2.95), (x + u, 3.25)]), color="#B91C1C", width=1.6)
    x += 2.66
    grains(x, 3.5)
    for u, s in ((-0.6, 0.8), (-0.25, 1.0), (0.1, 1.05), (0.45, 0.95), (0.75, 0.7)):
        c.path(smooth([(x + u, 3.95), (x + u + 0.08, 3.95 + 0.5 * s), (x + u - 0.05, 3.95 + s)]), color=CELL, width=1.3)
        c.circle((x + u - 0.05, 4.0 + s), 0.1, fill=CELL, color=CELL, width=0.6)
    x += 2.66
    jar(c, x, 2.7, 1.7, 2.4, 0.8, tint(SOY, 0.65), lid=False)
    scissors(c, x - 0.35, 3.4, 0.2, 200)
    scissors(c, x + 0.4, 3.85, 0.2, 20)
    words(c, x, 5.42, "salt", color=GREY)
    x += 2.66
    jar(c, x, 2.7, 1.7, 2.4, 0.8, tint(SOY, 0.4), lid=False)
    cocci(c, x - 0.35, 3.3, 4, 0.1, 20, CELL)
    yeast(c, x + 0.3, 3.95, 0.25)
    words(c, x, 5.42, "three to six", color="mutedtext")
    x += 2.66
    jar(c, x, 3.4, 1.4, 1.9, 0.85, SOY, lid=False)
    for u in (-0.4, 0, 0.4):
        c.path(smooth([(x + u, 2.45), (x + u + 0.12, 2.7), (x + u - 0.1, 2.95), (x + u, 3.25)]), color="#B91C1C", width=1.6)
