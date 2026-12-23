"""S2, Chapter 1, fig:pud-heap-and-sheet. A spoon of water in a narrow cup and the same spoon of water on a wide plate."""

from _s2 import WATER, WATER_EDGE, Art, oval, page, person, pool, rim, strip, tube

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-01-heap-and-sheet", size=(FULL, 2.8), kind="drawing",
        alt="Two pictures. On the left Sam stands behind a table with a small cup of clear plastic. The water stands deep in it. On the right Mai has a "
            "wide white plate. The same water lies on it as a thin wide pool. An empty spoon lies beside the cup and beside the plate.")
def heap_and_sheet(c):
    page(c, FULL, 2.8)
    def behind(k, b):
        person(c, ("sam", "mai")[k], (b[0] + 3.25, b[1] + 0.95), 0.72, look=(0, -1.0), left=(-1.45, 1.75), right=(1.45, 1.75), legs=False)


    b1, b2 = strip(c, 2, FULL, 2.8, top=2.75, behind=behind)
    for b in (b1, b2):
        a = Art(c, (b[0] + 5.0, b[1] + 0.5), 1.0, turn=-40)
        a.shape(tube([(0, 0.75), (0, 2.0)], 0.13, 0.2), "#C7CDD6", "#46505C", 1.2)
        a.shape(oval((0, 0.45), 0.27, 0.42), "#DDE2E8", "#46505C", 1.2)
        a.shape(oval((0, 0.45), 0.18, 0.31), "#C7CDD6", None)
    a = Art(c, (b1[0] + 3.25, b1[1] + 0.75))
    cup = [(-0.42, 0.05), (0.42, 0.05), (0.56, 1.45), (-0.56, 1.45)]
    a.shape(oval((0, 0.1), 0.6, 0.12), "#C9B08A", None, opacity=0.6)
    a.shape(cup, "#FCF3CE", None)
    a.shape([(-0.42, 0.05), (0.42, 0.05), (0.505, 0.9), (-0.505, 0.9)], WATER, None)
    a.shape(oval((0, 0.9), 0.505, 0.1), "#A9DBF2", WATER_EDGE, 1.0)
    a.shape(cup, "none", "#8A6A1E", 1.6)
    a.shape(oval((0, 1.45), 0.56, 0.11), "none", "#8A6A1E", 1.6)
    a = Art(c, (b2[0] + 2.55, b2[1] + 1.45), 0.92)
    a.shape(oval((0, -0.1), 2.35, 0.95), "#C9B08A", None, opacity=0.6)
    a.shape(oval((0, 0), 2.3, 0.92), "#FFFFFF", "#5B6472", 1.5)
    a.shape(oval((0, 0.02), 1.75, 0.66), "#F4F6F8", "#B9C1CB", 1.1)
    pool(a.sub((0, 0.0), 1.45), rim(1.0))
