"""F7, Chapter 1, fig:kal-propeller. Three turns of a windmill that fit, and its mirror image, which does not."""

from _f7 import MIRROR, SAME, TURN, page
from _f7_01 import cross, hook, windmill

from chb.figlib import FULL, figure


@figure("f7-01-propeller-has-no-mirror", size=(FULL, 1.95), kind="drawing",
        alt="Four windmills with three bent blades. The first three are the windmill after doing nothing, after 120 and after 240 degrees. They look the same, and each has a green hook. The fourth is the mirror image, drawn over the grey outline of the first. Its blades bend the other way, and it has a red cross.")
def propeller(c):
    page(c, FULL, 1.95)
    for k, x in enumerate((1.7, 5.0, 8.3)):
        windmill(c, (x, 2.8), 1.45, turn=120 * k, dot=0)
        c.label((x - 0.35, 0.45), ("E", r"120^\circ", r"240^\circ")[k], pos="center", color=SAME if k == 0 else TURN)
        hook(c, (x + 0.55, 0.45))
    c.segment((9.95, 0.3), (9.95, 4.6), color="light", width=0.8)
    windmill(c, (11.7, 2.8), 1.45, fill=None, color="muted", dash="dashed", width=0.9)
    windmill(c, (11.7, 2.8), 1.45, flip=True, color=MIRROR, fill="#FBEBD9", dot=0)
    c.text((11.45, 0.45), "mirror", color=MIRROR)
    cross(c, (12.55, 0.45))
