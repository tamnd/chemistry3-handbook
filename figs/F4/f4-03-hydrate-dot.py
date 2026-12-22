"""F4, Chapter 3, fig:sal-dot. Formula and name of copper(II) sulfate pentahydrate, part by part."""

from _f4_tags import COUNT, MARK, PLUS, page, tag

from chb.figlib import WIDE, figure


@figure("f4-03-hydrate-dot", size=(WIDE, 1.35), aspect="auto", kind="story",
        alt="The formula CuSO4, a raised dot, 5 and H2O in tags, and under it the name in tags: copper(II) sulfate, penta, "
            "hydrate. The tag of the salt stands over the name of the salt, the 5 over penta and H2O over hydrate. The "
            "raised dot says: together with.")
def hydrate_dot(c):
    page(c, WIDE, 1.35)
    for x, w, colour, tex, words in ((0.8, 3.6, PLUS, r"\mathrm{CuSO_4}", "copper(II) sulfate"),
                                     (5.6, 1.5, COUNT, "5", "penta"), (7.1, 2.2, MARK, r"\mathrm{H_2O}", "hydrate")):
        tag(c, x, 2.0, tex, w, colour, math=True, h=0.72)
        tag(c, x, 0.45, words, w, colour, h=0.72)
        c.segment((x + w / 2, 1.27), (x + w / 2, 1.9), color=colour, width=1.0)
    c.circle((5.0, 2.36), 0.07, n=24, fill="ink", color="ink")
    c.text((5.0, 3.05), "together with", color="muted")
