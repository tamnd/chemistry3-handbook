"""E2, Chapter 3: a photograph of a thunder cloud with a flat top."""

from _e2_03 import FULL, figure
from chb.figlib import MARK, photo

COLOURS = "real"


@figure("e2-03-a-thunder-cloud-with-a-flat-top", size=(FULL, 2.4), kind="photograph",
        alt="A photograph from above and from the side: a wide white cloud with a flat top like a lid, over many small round clouds. A small rough bump rises from the flat top.")
def anvil(c):
    p = photo.show(c, photo.read("photos/thunder-cloud-anvil"), width=13.2, credit=False)
    for at, said, to in (((770, 125), "a bump goes through", (1.3, 0.95)), ((330, 95), "the flat top, at the tropopause", (0.0, 0.0)), ((600, 300), "small clouds far below", (0.0, 0.0))):
        x, y = p.p(at)
        q = (x + to[0], y + to[1])
        if to != (0.0, 0.0):
            c.segment((x, y), q, color="white", width=2.4, layer=MARK)
            c.segment((x, y), q, width=0.8, layer=MARK)
            c.point((x, y), r=1.6)
        c.label(q, said, pos="right" if to != (0.0, 0.0) else "center", math=False, halo=True)
