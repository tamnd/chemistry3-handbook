"""T4, Chapter 11, fig:btx-rods-pack-better. Straight and bent pieces in a box of one size, drawn flat, with the measured heat of melting."""

from _t4_11 import BACK, FULL, META, PARA, f, figure, page, rod, words

H = 3.05


@figure("t4-11-rods-pack-better", size=(FULL, H), kind="crystal", aspect="auto",
        alt="Two boxes of the same size. In the left one straight pieces with a ball at both ends lie side by side in close rows. In the right one bent pieces lie with gaps between them. The heat of "
            "melting is 17.1 kilojoules a mole on the left and 11.4 on the right.")
def draw(c):
    page(c, FULL, H)
    for x0, name, ink, heat in ((0.3, "para: straight pieces", PARA, "17.1"), (7.0, "meta: bent pieces", META, "11.4")):
        c.rounded_rect(x0, 1.35, x0 + 6.3, 6.6, 0.1, color="ink", width=1.4, layer=BACK, fill="#ffffff")
        words(c, x0 + 3.15, 7.15, name, colour=ink)
        words(c, x0 + 3.15, 0.75, f"heat of melting: {heat} kJ/mol")
    for j in range(3):
        for i in range(8):
            rod(c, 0.86 + 0.735 * i, 2.23 + 1.74 * j, turn=90, colour=PARA, s=1.42)
    for j in range(3):
        for i in range(5):
            flip = (i + j) % 2
            rod(c, 7.75 + 1.18 * i, 2.35 + 1.7 * j + (0.1 if flip else -0.1), turn=30 if flip else 210, colour=META, kind="meta", s=1.42)
