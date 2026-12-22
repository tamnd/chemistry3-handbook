"""F4, Chapter 8, fig:chn-old-names. Where meth-, eth-, prop- and but- come from."""

from _f4_chain import COUNT, STEM, page
from _f4_tags import tag

from chb.figlib import FULL, figure

FOUR = ((1, "wood spirit", "the liquid from heated wood", "from Greek words for wine and wood"),
        (2, "ether", "a liquid made from alcohol", "from the Greek word for clear sky"),
        (3, "propionic acid", "the first of the fatty acids", "from Greek words for first and fat"),
        (4, "butyric acid", "smells in old butter", "from the Greek word for butter"))


@figure("f4-08-four-old-names", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Four rows. Meth in methane comes from wood spirit, and that name from Greek words for wine and wood. Eth in ethane comes from "
            "ether, from the Greek word for clear sky. Prop in propane comes from propionic acid, from words for first and fat. But in "
            "butane comes from butyric acid, from the Greek word for butter.")
def four_old_names(c):
    page(c, FULL, 1.95)
    for k, (n, thing, what, root) in enumerate(FOUR):
        y = 3.95 - k * 1.14
        c.text((0.45, y + 0.31), rf"\strut {n}", color="mutedtext")
        x = tag(c, 0.8, y, STEM[n], 1.3, COUNT)
        tag(c, x, y, "ane", 1.0)
        c.arrow((4.5, y + 0.31), (3.4, y + 0.31), color=COUNT, width=1.1)
        c.text((4.75, y + 0.55), rf"\strut \textbf{{{thing}}}, {what}", pos="right", gap=0)
        c.text((4.75, y + 0.09), rf"\strut {root}", pos="right", gap=0, color="mutedtext")
