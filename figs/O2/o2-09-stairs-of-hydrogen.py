"""O2, Chapter 9, fig:bnz-stairs. Three rings above cyclohexane, and the height that the pattern asks for."""

from _o2_09 import HEAT, OUT, WRONG, page, span, sticks, words

from chb.figlib import FULL, figure, tint

H = 3.45
FLOOR, UNIT = 0.95, 6.4 / 355.8


@figure("o2-09-stairs-of-hydrogen", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Heights above cyclohexane in kJ/mol. Cyclohexene stands at 118.6, cyclohexa-1,3-diene at 229.6 and benzene at 205.3. A dashed level at 355.8 is the place of a ring with three "
            "separate double bonds. A double arrow from benzene to the dashed level has the number 150.5.")
def stairs(c):
    page(c, FULL, H)
    y = lambda v: FLOOR + UNIT * v  # noqa: E731
    c.path([(0.3, FLOOR), (13.2, FLOOR)], color="ink", width=1.6)
    words(c, 0.4, FLOOR - 0.4, "cyclohexane, the floor", pos="right")
    for x, name, d in ((2.1, "cyclohexene", (1,)), (5.6, "cyclohexa-1,3-diene", (1, 3)), (9.2, "benzene", (0, 2, 4))):
        v = HEAT[name][0]
        c.polygon([(x - 1.1, FLOOR), (x + 1.1, FLOOR), (x + 1.1, y(v)), (x - 1.1, y(v))], fill=tint(OUT, 0.88), color=None, layer=0)
        c.path([(x - 1.1, y(v)), (x + 1.1, y(v))], color=OUT, width=2.0)
        c.path([(x + 0.75, y(v) - 0.08), (x + 0.75, FLOOR + 0.05)], color=OUT, width=1.0, arrow="->")
        words(c, x - 0.15, (FLOOR + y(v)) / 2 + (0.25 if name == "cyclohexene" else 0.0), f"${v}$", OUT)
        sticks(c, x, y(v) + 0.85, 6, d, bondlength=0.6)
    words(c, 2.1, y(118.6) + 1.75, "cyclohexene")
    words(c, 5.6, y(229.6) + 1.75, "cyclohexa-1,3-diene")
    c.path([(7.7, y(355.8)), (13.0, y(355.8))], color=WRONG, width=1.6, dash="dashed")
    words(c, 13.0, y(355.8) + 0.35, r"$3\times 118.6 = 355.8$", WRONG, "left")
    span(c, 11.0, y(205.3), y(355.8))
    c.path([(10.35, y(205.3)), (11.4, y(205.3))], color="muted", width=0.7, dash="dotted")
    words(c, 11.2, (y(205.3) + y(355.8)) / 2, "150.5 kJ/mol", WRONG, "right")
    words(c, 9.2, y(205.3) + 1.75, "benzene")
    words(c, 0.4, 8.35, "heat with hydrogen, in kJ/mol", OUT, "right")
