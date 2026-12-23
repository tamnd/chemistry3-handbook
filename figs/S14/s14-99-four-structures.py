"""S14, Tables, fig:s14-four-structures. The four kinds of solid on one page: the net, the particles, what holds them, and four tests."""

from _s14_12 import COLOUR, KINDS, NETS, badge, page

from chb.figlib import FULL, figure, tint

COLOURS = "real"
H = 3.55
HEAD = {"molecular": "molecules", "ionic": "ions", "metallic": "metal", "giant": "giant covalent"}
ROWS = [("example", ("dry ice", "table salt", "copper", "diamond")),
        ("particles", ("molecules", "ions of two signs", "atoms in a pool", "atoms")),
        ("what holds", ("weak forces", "plus and minus", "shared by all", "shared pairs")),
        ("melts", ("early", "late", "mostly late", "late")),
        ("a tap", ("crumbles", "snaps", "dents", "hard, can snap")),
        ("current", ("no", "melted or in water", "yes, as a solid", "mostly no"))]


@figure("s14-99-four-structures", size=(FULL, H), kind="particles",
        alt="A table with four columns, each with a small block of particles at the top: molecules, ions, metal and giant covalent. The rows below give an example, the "
            "particles, what holds them, when they melt, what a tap with a hammer does, and if they carry a current.")
def four(c):
    page(c, FULL, H)
    left, w = 1.72, 2.9
    for k, kind in enumerate(KINDS):
        x = left + w * (k + 0.5)
        c.path([(x - w / 2 + 0.05, 0.12), (x + w / 2 - 0.05, 0.12), (x + w / 2 - 0.05, 8.9), (x - w / 2 + 0.05, 8.9)], closed=True, color=None, fill=tint(COLOUR[kind], 0.93))
        NETS[kind](c, x, 6.55, {"molecular": 1.65, "ionic": 1.42, "metallic": 1.5, "giant": 1.65}[kind])
        badge(c, x - 1.05, 8.55, kind, w=0.5, h=0.36)
        c.text((x - 0.72, 8.55), r"\strut " + HEAD[kind], pos="right", size="small", gap=0, color=COLOUR[kind])
    for j, (name, cells) in enumerate(ROWS):
        y = 4.45 - 0.78 * j
        c.segment((0.1, y + 0.39), (left + 4 * w, y + 0.39), color="#C5CBD3", width=0.5)
        c.text((0.12, y), r"\strut " + name, pos="right", size="small", gap=0, color="muted")
        for k, cell in enumerate(cells):
            c.text((left + w * (k + 0.5), y), r"\strut " + cell, size="small", gap=0)
