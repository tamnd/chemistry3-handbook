"""F4, Chapter 4, fig:cpx-bis. Two sets of counting words, and why the second set is needed."""

from _f4_tags import COUNT, MARK, MINUS, STRUT, cross, hook, page, tag

from chb.figlib import FULL, figure

SHORT = (("2", "di", "aqua", 0.6), ("3", "tri", "ammine", 0.65), ("4", "tetra", "chlorido", 0.95))
LONG = (("2", "bis", 0.65), ("3", "tris", 0.7), ("4", "tetrakis", 1.35))


@figure("f4-04-bis-and-tris", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Left, for short names: diaqua, triammine, tetrachlorido. Right, for names with a count in them: bis, tris and "
            "tetrakis, each before ethane-1,2-diamine in round brackets. Below, diethane-1,2-diamine is crossed out, and "
            "bis(ethane-1,2-diamine) has a hook.")
def bis_and_tris(c):
    page(c, FULL, 2.35)
    c.text((0.1, 5.6), STRUT + "short names", pos="right", gap=0, color="muted")
    c.text((5.6, 5.6), STRUT + "names with a count in them", pos="right", gap=0, color="muted")
    c.segment((4.95, 1.75), (4.95, 5.8), color="light", width=0.8)
    for k, ((n, word, name, w), (_, much, v)) in enumerate(zip(SHORT, LONG, strict=True)):
        y = 4.45 - 1.0 * k
        c.text((0.1, y + 0.31), STRUT + n, pos="right", gap=0)
        u = tag(c, 0.6, y, word, w, COUNT)
        tag(c, u, y, name, 1.5)
        c.text((5.6, y + 0.31), STRUT + n, pos="right", gap=0)
        u = tag(c, 6.1, y, much, v, MARK)
        tag(c, u, y, "(ethane-1,2-diamine)", 3.6)
    c.segment((0.1, 1.55), (13.3, 1.55), color="light", width=0.8)
    cross(c, 0.35, 0.75)
    u = tag(c, 0.75, 0.44, "di", 0.5, MINUS)
    u = tag(c, u, 0.44, "ethane-1,2-", 1.95)
    u = tag(c, u, 0.44, "di", 0.5, MINUS)
    tag(c, u, 0.44, "amine", 1.1)
    hook(c, 6.35, 0.75)
    u = tag(c, 6.75, 0.44, "bis", 0.65, MARK)
    u = tag(c, u, 0.44, "(ethane-1,2-", 2.1)
    u = tag(c, u, 0.44, "di", 0.5, COUNT)
    tag(c, u, 0.44, "amine)", 1.2)
