"""M1, Chapter 14: four things of plastic with one helper each."""

from _m1_14 import GREY, RADICAL, THREE, TWO, bar, page, panel, tint, words

from chb.figlib import FULL, figure

H = 1.75


@figure("m1-14-check-what-is-it-for", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four boxes. Garden hose: 40 percent plasticizer. Garden chair: 0.1 percent antioxidant. Drain pipe: 25 percent chalk. Toy "
             "brick: 1 percent colour.")
def four_things(c):
    page(c, FULL, H)
    things = (("garden hose", "PVC", "40 \\% plasticizer", TWO), ("garden chair", "polypropylene", "0.1 \\% antioxidant", THREE), ("drain pipe", "PVC", "25 \\% chalk", GREY), ("toy brick", "ABS", "1 \\% colour", RADICAL))
    for k, (name, chain_, helper, ink) in enumerate(things):
        x = 0.2 + 3.3 * k
        panel(c, x, 0.3, x + 3.1, 4.15, ink, k=0.95)
        m = x + 1.55
        if k == 0:
            for r in (0.62, 0.46, 0.3):
                c.circle((m, 3.2), r, fill=None, color=ink, width=2.4)
            c.path([(m + 0.62, 3.2), (m + 0.66, 2.75), (m + 1.1, 2.62)], color=ink, width=2.4)
        elif k == 1:
            c.path([(m - 0.5, 3.85), (m - 0.4, 3.1), (m + 0.45, 3.1)], color=ink, width=2.6)
            c.segment((m - 0.4, 3.1), (m - 0.55, 2.55), color=ink, width=2.2)
            c.segment((m + 0.45, 3.1), (m + 0.55, 2.55), color=ink, width=2.2)
        elif k == 2:
            bar(c, m - 0.95, 2.95, m + 0.6, 3.45, ink)
            c.circle((m + 0.75, 3.2), 0.36, fill="white", color=ink, width=2.0)
            c.circle((m + 0.75, 3.2), 0.25, fill=tint(GREY, 0.6), color=ink, width=0.8)
        else:
            bar(c, m - 0.7, 2.75, m + 0.7, 3.35, ink)
            for a in (-0.42, 0.0, 0.42):
                bar(c, m + a - 0.13, 3.35, m + a + 0.13, 3.55, ink)
        words(c, m, 2.05, name)
        words(c, m, 1.45, chain_, "mutedtext")
        words(c, m, 0.8, helper, ink)
