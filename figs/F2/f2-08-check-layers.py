"""F2, Chapter 8, fig:dis-check-layers. Three funnels without colours; the volumes are in the picture."""

from _f2_08_funnel import funnel

from chb.figlib import WIDE, figure

LOW, UP = "#E3E6EA", "#F4F2EA"
PAIRS = ((80, 30, "hexane"), (30, 80, "dichloromethane"), (30, 80, "ethyl acetate"))    # mL below, mL above
DENSITY = {"hexane": 0.659, "dichloromethane": 1.326, "ethyl acetate": 0.900}
WATER_IS = ["below" if DENSITY[name] < 0.998 else "above" for *_, name in PAIRS]
assert WATER_IS == ["below", "above", "below"]


@figure("f2-08-check-layers", size=(WIDE, 2.4), panels=3, kind="apparatus",
        alt="Three separating funnels with two clear layers each. In the first the lower layer is large and the upper one small. In the second and the third the lower layer is small and the upper one large, "
            "and these two look the same.")
def three(*cs):
    for c, (low, up, name) in zip(cs, PAIRS, strict=True):
        c.view(-5, 5, -5.4, 15)
        c.caption = f"water, {name}"
        funnel(c, (0, 0), [(low, LOW), (up, UP)])
