"""F4, Chapter 6, fig:dep-alpha-beta. The two rings of D-glucose differ at carbon 1."""

from _f4_06 import haworth, page, ring_groups

from chb.figlib import FULL, figure

RING = (7, 6, 5, 4, 3, 2)


@figure("f4-06-alpha-and-beta", size=(FULL, 2.1), aspect="auto", kind="structure",
        alt="Two rings of D-glucose, C6H12O6. They are the same at carbons 2 to 5. At carbon 1 the OH group is down in the alpha "
            "form and up in the beta form.")
def alpha_and_beta(c):
    page(c, FULL, 2.1, low=0.0)
    for x, name, letter, way in ((3.1, "alpha-d-glucose", "α", "down"), (10.0, "beta-d-glucose", "β", "up")):
        groups = ring_groups(f"structures/{name}.yaml", RING)
        assert groups[1][way] == "OH" and groups[5]["up"] == "CH2OH"
        haworth(c, (x, 2.95), groups, size=1.3, colors={(1, way): "accent"}, stress=(1,))
        c.text((x, 0.4), f"{letter}-D-glucose: OH {way} at carbon 1")
