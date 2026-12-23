"""F7, Chapter 1, fig:kal-ammonia-mirror. One mirror plane of ammonia, in space and from the top."""

from _f7 import MIRROR, page, plane
from _f7_01 import polar

from chb.figlib import FULL, elements, figure, models, molecules


@figure("f7-01-mirror-through-ammonia", size=(FULL, 2.2), kind="molecule-3d",
        alt="Left, ammonia with an orange plane that one can see through. The nitrogen atom and one hydrogen atom lie in it. Right, the same from the top: the plane is a broken line through nitrogen and hydrogen atom 1, and an orange arrow with two heads joins the hydrogen atoms 2 and 3.")
def mirror(c):
    page(c, FULL, 2.2)
    v = (-68, 20, 1.35, (3.3, 2.9))
    models.molecule(c, molecules.structure("structures/ammonia.yaml"), *v[:2], scale=v[2], at=v[3], more=plane(c, (0, 0, 1), *v, half=1.45, up=(0, 1, 0)))
    at = (9.7, 2.6)
    c.segment(polar(2.2, 90, at), polar(2.2, -90, at), color=MIRROR, width=1.6, dash="dashed")
    c.label((at[0] + 0.2, 0.7), r"\sigma", pos="right", color=MIRROR)
    ends = [polar(1.5, a, at) for a in (90, 210, 330)]
    for k, p in enumerate(ends):
        c.segment(at, p, width=1.4)
        elements.atom(c, p, "H", 0.3)
        c.text((p[0] + (0.6 if k != 1 else -0.6), p[1]), str(k + 1), color="mutedtext")
    c.arrow((ends[1][0] + 0.4, ends[1][1] - 0.15), (ends[2][0] - 0.4, ends[2][1] - 0.15), color=MIRROR, width=1.4, both=True)
    elements.atom(c, at, "N", 0.38)
