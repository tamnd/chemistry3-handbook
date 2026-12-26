"""P7, Chapter 12, fig:pou-pipe-with-zinc. A block of zinc in the ground pays for a pipe."""

from _p7 import CATION, METAL, STRUT, ZINC, electron, page, plate, tint

from chb.figlib import BACK, FULL, MARK, figure

O = "#DC2626"


@figure("p7-12-pipe-with-zinc", size=(FULL, 2.8), kind="drawing",
        alt="A cut through the ground. On the left lies a pipe with a coat and one hole in it, on the right a block of zinc. A wire goes from the zinc over the ground to the pipe, with "
            "electrons that move to the pipe. In the soil zinc ions leave the block, and an oxygen molecule comes to the hole.")
def zinc(c):
    page(c, FULL, 2.8)
    ground = 4.7
    c.path([(0.3, 0.3), (13.16, 0.3), (13.16, ground), (0.3, ground)], closed=True, color=None, fill=tint("#8B5E34", 0.76), layer=BACK)
    c.segment((0.3, ground), (13.16, ground), width=1.2, color="#4D7C0F")
    x0, x1, y0, y1 = 0.8, 7.0, 2.6, 3.7
    c.path([(x0, y0 - 0.17), (x1, y0 - 0.17), (x1, y1 + 0.17), (x0, y1 + 0.17)], closed=True, width=0.6, fill="#292524")
    plate(c, x0, y0, x1, y1, METAL)
    c.text(((x0 + x1) / 2 - 0.6, (y0 + y1) / 2), STRUT + "pipe of steel", color="white")
    c.path([(5.1, y0 - 0.2), (5.9, y0 - 0.2), (5.9, y0), (5.1, y0)], closed=True, color=None, fill=tint("#8B5E34", 0.76), layer=MARK)
    c.text((0.9, 2.05), STRUT + "black coat", pos="right", gap=0)
    plate(c, 11.0, 2.0, 12.2, 3.9, ZINC)
    c.text((11.6, 2.95), STRUT + "zinc")
    c.path([(6.4, y1 + 0.17), (6.4, 5.6), (11.6, 5.6), (11.6, 3.9)], width=1.3)
    for x in (8.2, 9.0, 9.8):
        electron(c, x, 5.6, 0.14)
    c.arrow((9.9, 6.05), (8.1, 6.05), width=0.9)
    c.text((9.0, 6.1), STRUT + "electrons", pos="above", gap=2)
    c.arrow((10.9, 2.6), (10.0, 2.6), width=1.0, color=CATION)
    c.label((9.9, 2.6), r"\mathrm{Zn^{2+}}", pos="left", gap=2)
    for dx in (-0.2, 0.2):
        c.circle((5.5 + dx, 1.15), 0.25, width=0.8, fill=tint(O, 0.45), layer=MARK)
    c.arrow((5.5, 1.5), (5.5, 2.3), width=1.0)
    c.label((6.0, 1.15), r"\mathrm{O_2}", pos="right", gap=2)
    c.text((8.0, 1.15), STRUT + "ions in the wet soil close the circle", pos="right", gap=0)
