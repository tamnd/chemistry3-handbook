"""P1, Chapter 11, fig:sha-name-without-the-pair. All groups give the arrangement, the atoms give the name of the shape."""

from chb.figlib import FULL, domains, figure


@figure("p1-11-name-without-the-pair", size=(FULL, 1.75), panels=4, share=False, kind="molecule-3d",
        alt="An atom N with three H and a lone pair as a lobe, and beside it the same atoms without the lobe: a low pyramid. "
            "Then an atom O with two H and two lobes, and beside it the same atoms without the lobes: a bent line.")
def name_without_the_pair(*panels):
    for k, (centre, lone) in enumerate((("N", 1), ("O", 2))):
        n, shape = domains.names(4, lone)
        assert (n, shape) == ("tetrahedral", ("trigonal pyramidal", "bent")[k])
        for lobes, c in zip((True, False), panels[2 * k: 2 * k + 2], strict=True):
            domains.groups(c, 4, lone, centre=centre, ends="H", lobes=lobes, turn=20 if k == 0 else 30, tilt=12 if k == 0 else 6, scale=0.72)
            c.caption = "four groups" if lobes else ("a pyramid" if k == 0 else "a bent line")
