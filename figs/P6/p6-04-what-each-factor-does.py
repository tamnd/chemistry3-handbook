"""P6, Chapter 4, fig:mon-factors. What twice the mass, twice the room and twice the temperature add."""

from _p6_04 import ENERGY, FACTOR, FULL, GREY, R, SMALL, WAY, ladder_in_box, log, page, rect, words

from chb.figlib import figure


@figure("p6-04-what-each-factor-does", size=(FULL, 3.3), kind="drawing",
        alt="Four boxes with the levels of one direction and a line for kT. The gas at the start; twice the mass, with closer "
            "levels; twice the room, with closer levels in a wider box; twice the temperature, with the old levels and a "
            "line twice as high. Under the last three stand bars for what is added to a mole: 8.64, 5.76 and 8.64 joules per "
            "kelvin and mole.")
def f(c):
    page(c, FULL, 3.3)
    add = (1.5 * R * log(2), R * log(2), 1.5 * R * log(2))
    assert [f"{v:.2f}" for v in add] == ["8.64", "5.76", "8.64"]
    y0, step, kt, high = 3.55, 0.15, 1.55, 3.6
    wide = 2 ** (1 / 3)
    rows = ((0.7, 2.1, step, kt, "at the start", None), (4.0, 2.1, step / 2, kt, "mass", add[0]),
            (7.2, 2.1 * wide, step / wide**2, kt, "room", add[1]), (10.7, 2.1, step, 2 * kt, "temperature", add[2]))
    for x, w, s, line, name, v in rows:
        ladder_in_box(c, x, y0, w, high, s, below=line, color=WAY)
        c.segment((x - 0.2, y0 + line), (x + w + 0.2, y0 + line), color=ENERGY, width=1.2, dash="dashed")
        words(c, x + w + 0.25, y0 + line + 0.05, "$kT$" if line == kt else "$2kT$", pos="right", color=ENERGY, size=SMALL)
        m = x + w / 2
        words(c, m, 7.95, name if v is None else r"$2\times$ " + name)
        if v is None:
            words(c, m, 1.9, "added to", size=SMALL, color=GREY)
            words(c, m, 1.5, "a mole,", size=SMALL, color=GREY)
            words(c, m, 1.1, "J/(K mol)", size=SMALL, color=GREY)
        else:
            rect(c, m - 0.4, 0.55, m + 0.4, 0.55 + 0.23 * v, color=FACTOR, fill=FACTOR, k=0.6)
            words(c, m, 0.85 + 0.23 * v, f"+{v:.2f}", color=FACTOR)
    c.segment((3.4, 0.55), (13.1, 0.55), width=0.8)
