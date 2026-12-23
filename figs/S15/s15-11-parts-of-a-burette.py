"""S15, Chapter 11, fig:bur-parts-of-a-burette. A burette over a flask with the names of the parts."""

from _s15 import page
from _s15_11 import MARK, burette, flask

from chb.figlib import FULL, figure, tint


@figure("s15-11-parts-of-a-burette", size=(FULL, 3.4), kind="apparatus",
        alt="A long narrow tube held upright by a stand. Its scale has 0 at the top and 50 at the bottom. The tube is filled with a clear liquid up to the line 0. At its lower end is a tap and a narrow tip, which points into the neck of a flask with some liquid. Under the flask lies white paper.")
def f(c):
    page(c, FULL, 3.4)
    x = 5.6
    c.path([(2.6, 0.12), (8.2, 0.12), (8.2, 0.32), (2.6, 0.32)], closed=True, width=0.7, fill=tint("ink", 0.75))      # the foot of the stand
    c.segment((3.4, 0.32), (3.4, 8.3), width=2.4, color="muted")
    c.path([(4.35, 0.32), (7.0, 0.32), (7.0, 0.4), (4.35, 0.4)], closed=True, width=0.7, fill="white")
    flask(c, x, 0.42, 0.9, 0.75)
    at = burette(c, x, 2.35, 4.4, 0.0, w=0.46, left=False)
    c.segment((3.4, at(17)), (x - 0.23, at(17)), width=1.8, color="muted")
    names = ((at(0), x + 0.75, "zero is at the top"), (at(28), x + 0.3, "the known solution"), (at(50), x + 0.85, "50 mL is at the bottom"), (2.96, x + 0.5, "the tap"),
             (1.0, x + 0.75, "the unknown acid and the dye"), (0.36, x + 1.45, "white paper"))
    ys = [at(0), at(28), at(50), 2.75, 1.45, 0.62]
    for (y, x1, words), v in zip(names, ys, strict=True):
        c.segment((x1, y), (8.55, v), color=MARK, width=0.7)
        c.text((8.6, v), words, pos="right", gap=1)
