"""O1, Chapter 10, fig:alk-three-butenes. Three butenes over one butane, with the heats of hydrogenation as heights."""

from _o1_10 import GREY, HEAT, LOW, mid, page, words

from chb.figlib import FULL, figure

H, X0, Y100, UNIT, BASE = 2.9, 1.3, 1.95, 0.155, 0.95
NAMES = {"but-1-ene": "but-1-ene", "(Z)-but-2-ene": "2z-but-2-ene", "(E)-but-2-ene": "2e-but-2-ene"}
SHOW = {"but-1-ene": "but-1-ene", "(Z)-but-2-ene": r"(\textit{Z})-but-2-ene", "(E)-but-2-ene": r"(\textit{E})-but-2-ene"}


def y(e):
    return Y100 + UNIT * (e - 100)


@figure("o1-10-one-butane-three-butenes", size=(FULL, H), kind="energy-profile",
        alt="Energy in kilojoules per mole over butane, on a scale that begins at 100. But-1-ene stands at 125.0, (Z)-but-2-ene at 117.9 and "
            "(E)-but-2-ene at 114.8. A long arrow goes from each of them down to one common line at the bottom, which is butane.")
def butenes(c):
    page(c, FULL, H)
    c.path([(X0, y(100) - 0.25), (X0, y(130) + 0.2)], width=0.5, arrow="->")
    c.path([(X0, BASE), (X0, y(100) - 0.55)], width=0.5)
    for d in (0.25, 0.55):
        c.segment((X0 - 0.14, y(100) - d - 0.06), (X0 + 0.14, y(100) - d + 0.06), width=0.6)
    for e in (100, 110, 120, 130):
        c.tick((X0, y(e)), direction=(1, 0))
        c.text((X0, y(e)), str(e), pos="left", gap=4)
    c.tick((X0, BASE), direction=(1, 0))
    c.text((X0, BASE), "0", pos="left", gap=4)
    c.text((X0 + 0.2, y(130) + 0.1), "kJ/mol above butane", pos="right")
    c.segment((X0, BASE), (13.0, BASE), color=LOW, width=1.4)
    for k, (name, record) in enumerate(NAMES.items()):
        x, e = 3.6 + 3.7 * k, -HEAT[name]
        c.segment((x - 1.3, y(e)), (x + 1.3, y(e)), width=1.4)
        c.path([(x, y(e)), (x, BASE + 0.03)], color=LOW, width=0.9, arrow="->")
        words(c, x + 0.15, (y(e) + y(100)) / 2, f"{e:.1f}", LOW, "right")
        mid(c, record, x, y(e) + (0.62 if name.startswith("(Z)") else 0.5), bond=0.6)
        words(c, x - 0.15, y(e) - 0.35, SHOW[name], GREY, "left")
    mid(c, "butane", 5.45, 0.45, bond=0.5)
    words(c, 6.6, 0.42, "one butane for all three", GREY, "right")
