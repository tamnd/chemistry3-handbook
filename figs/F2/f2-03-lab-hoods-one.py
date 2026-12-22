"""F2, Chapter 3, fig:eha-lab-hoods-one. The paper lab: hoods A to F."""

from _f2_03 import STEEL, bottle
from _f2_03_hoods import box, scene

from chb.figlib import FULL, figure


@figure("f2-03-lab-hoods-one", size=(FULL, 3.35), kind="drawing",
        alt="Six hoods from the side, with a person on the left of each. A: the beaker stands at the front edge, and its vapour rises before the chest. B: the beaker stands "
            "deep inside, the sash is low, and nothing else is in the hood. C: a row of bottles stands at the back and covers the lower slot. D: the person leans in, with "
            "the head inside the hood. E: a large box stands on two blocks, and the beaker stands beside it, deep inside. F: the sash is pushed right up.")
def one(c):
    c.view(0, 13.4, 0, 8.47)
    s = 0.72
    where = [(1.75 + 4.45 * (i % 3), 4.75 - 4.45 * (i // 3)) for i in range(6)]
    a, b, cc, d, e, f = where
    scene(c, a, s, "A", work=0.36, out=True)
    scene(c, b, s, "B", work=1.75)
    scene(c, cc, s, "C", work=1.1, out=True)
    for x, h, colour in ((1.62, 1.0, STEEL), (1.98, 0.85, "#3E7D4F"), (2.34, 1.1, STEEL)):
        bottle(c, (cc[0] + x * s, cc[1]), 0.33 * s, h * s, colour)
    scene(c, d, s, "D", sash=2.75, work=1.45, out=True, reach=None, lean=1.0)
    scene(c, e, s, "E", work=1.05)
    for x in (1.5, 2.25):
        box(c, e, s, x, x + 0.16, 0, 0.36, 0.2)
    box(c, e, s, 1.45, 2.46, 0.36, 1.5)
    scene(c, f, s, "F", sash=2.9, work=1.5, out=True)
