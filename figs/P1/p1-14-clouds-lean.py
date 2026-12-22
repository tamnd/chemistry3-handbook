"""P1, Chapter 14, fig:sti-clouds-lean. Two atoms without charge: a chance lean of one cloud makes the other one lean."""

from _p1_14 import HOT, PULL

from chb.figlib import BACK, FULL, figure, tint

CLOUD, NUCLEUS, STEP, APART = 1.55, 0.16, 0.42, 4.1
MOMENTS = ((0, "both even: no pull"), (-1, "left cloud to the left"), (1, "left cloud to the right"))


@figure("p1-14-clouds-lean", size=(FULL, 2.0), panels=3, share=False, kind="drawing",
        alt="Three moments of two atoms side by side. First both clouds lie even around their nuclei. Then the cloud of the "
            "left atom has moved to the left, so its right side is slightly positive, and the cloud of the right atom has "
            "moved to the left too. Then both clouds lean to the right. In both cases arrows show that the atoms pull each other.")
def clouds_lean(*panels):
    for c, (lean, words) in zip(panels, MOMENTS, strict=True):
        for x, way in ((0, 1), (APART, -1)):
            c.circle((x + STEP * lean, 0), CLOUD, fill=tint(PULL, 0.72), width=0.8, layer=BACK)
            c.circle((x, 0), NUCLEUS, fill="ink", width=0.5)
            if lean:
                c.label((x + STEP * lean + 1.05 * lean, 0), "-", pos="center")
                c.label((x - 0.75 * lean, 0), "+", pos="center")
                c.arrow((x, 2.2), (x + way * 1.4, 2.2), color=HOT, width=1.6)
        c.view(-2.2, APART + 2.2, -2.0, 2.7)
        c.caption = words
