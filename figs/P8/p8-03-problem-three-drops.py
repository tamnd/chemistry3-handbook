from _p8_03 import METAL, body, cap, math, page

from chb.figlib import BACK, FULL, MAIN, MARK, figure

COLOURS = "real"


@figure("p8-03-problem-three-drops", size=(FULL, 1.75), kind="drawing",
        alt="Three drops on a grid of 1 millimetre. The foot of A is 6 squares wide and its top is 1 square high. B is 4 wide and 2 high. C "
            "is 3 wide and 3 high.")
def three(c):
    page(c, FULL, 1.75)
    s, y, x0 = 0.6, 0.85, 0.42
    for i in range(22):
        c.segment((x0 + i * s, y), (x0 + i * s, y + 5 * s), color="#C9CDD3", width=0.5, layer=BACK)
    for j in range(6):
        c.segment((x0, y + j * s), (x0 + 21 * s, y + j * s), color="#C9CDD3", width=0.5, layer=BACK)
    c.segment((x0, y), (x0 + 21 * s, y), color=METAL, width=1.6, layer=MARK)
    for name, left, w, h in (("A", 1, 6, 1), ("B", 9, 4, 2), ("C", 16, 3, 3)):
        x = x0 + (left + w / 2) * s
        body(c, cap(x, y, w * s, 2 * math.degrees(math.atan(2 * h / w))), k=0.6, width=1.5, layer=MAIN)
        c.text((x, 0.42), rf"\strut\textbf{{{name}}}")
