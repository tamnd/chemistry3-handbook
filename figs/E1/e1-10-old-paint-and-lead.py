"""E1, Chapter 10, fig:glu-old-paint-and-lead. Three questions before anybody touches old paint."""

from _e1_10 import box, cross, page, words

from chb.figlib import FULL, figure

ASK = (["Is the house from the years", "when paint had lead?"], ["Does the paint flake,", "or is work planned on it?"], ["Has a trained person", "tested it?"])
END = (["no: lead in it", "is unlikely"], ["no: leave it, keep it", "whole and clean"], ["no: ask the health", "office or the", "building office"])


@figure("e1-10-old-paint-and-lead", size=(FULL, 2.9), kind="story",
        alt="Three questions in boxes, one after another. Is the house from the years when paint had lead? If no, lead in it is unlikely. Does the paint flake, or is work planned on it? If no, leave it, "
            "keep it whole and clean. Has a trained person tested it? If no, ask the health office or the building office. If yes and there is lead, a trained firm does the work. Below: no sanding, no scraping, no burning.")
def lead(c):
    page(c, FULL, 2.9)
    w = 4.1
    for k in range(3):
        x0 = 0.1 + 4.62 * k
        box(c, x0, 5.55, x0 + w, 6.95, fill="#F0F9FF")
        words(c, x0 + w / 2, 6.25, ASK[k])
        c.arrow((x0 + w / 2, 5.5), (x0 + w / 2, 4.75), color="ink", width=1.2)
        v = w if k < 2 else w - 0.8
        box(c, x0, 3.2, x0 + v, 4.7, fill="white")
        words(c, x0 + v / 2, 3.95, END[k])
        if k < 2:
            c.arrow((x0 + w + 0.04, 6.25), (x0 + 4.58, 6.25), color="ink", width=1.2)
            words(c, x0 + w + 0.26, 6.62, "yes")
    x = 0.1 + 4.62 * 2 + w - 0.35
    c.arrow((x, 5.5), (x, 2.75), color="ink", width=1.2)
    box(c, 7.4, 1.5, 13.44, 2.7, fill="#ECFDF5")
    words(c, 10.42, 2.1, ["yes, and there is lead:", "a trained firm does the work"])
    words(c, 12.55, 5.1, "yes", pos="left", gap=0)
    for y, t in ((2.6, "no sanding"), (1.85, "no scraping"), (1.1, "no burning")):
        cross(c, 0.5, y, 0.16)
        words(c, 0.95, y, t, pos="right", gap=0)
    words(c, 3.2, 1.85, ["until you know", "what is in it"], pos="right")
