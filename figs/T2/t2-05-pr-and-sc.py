"""T2, Chapter 5, fig:cnv-pr-and-sc. Two layers on a warm plate in air, water and oil."""

from _t2 import HEAT, MOMENTUM, hatch, says, words
from _t2_05 import BACK, FILL, PR, math, page, stream, tint

from chb.figlib import FULL, figure

FLUIDS = (("air", PR["air"], "0.71"), ("water", PR["water"], "7.0"), ("a thick oil", 1000.0, "1000"))


@figure("t2-05-pr-and-sc", size=(FULL, 2.7), kind="graph",
        alt="Three warm plates in a stream from the left. Two layers grow along each plate, one for the speed and one for the "
            "temperature. In air both are nearly equal. In water the warm layer is half as thick as the slow one, and in oil it is a tenth of it.")
def views(c):
    page(c, FULL, 2.7)
    for i, (name, pr, value) in enumerate(FLUIDS):
        x, y, w = 0.9 + 4.25 * i, 1.75, 3.2
        layer = lambda s, k=1.0: y + 2.35 * k * math.sqrt(s / w)                                 # noqa: E731,B023
        ss = [w * (n / 80) ** 2 for n in range(81)]
        cold = pr ** (-1 / 3)
        c.path([(x, y)] + [(x + s, layer(s)) for s in ss] + [(x + w, y)], closed=True, color=None, fill=tint(MOMENTUM, 0.8), layer=BACK)
        c.path([(x, y)] + [(x + s, layer(s, cold)) for s in ss] + [(x + w, y)], closed=True, color=None, fill=tint(HEAT, 0.6), opacity=0.75, layer=FILL)
        c.path([(x + s, layer(s)) for s in ss], color=MOMENTUM, width=1.7)
        c.path([(x + s, layer(s, cold)) for s in ss], color=HEAT, width=1.7)
        hatch(c, x, y - 0.25, x + w, y)
        for h in (0.45, 1.25, 2.05):
            stream(c, (x - 0.65, y + h), (x - 0.12, y + h), width=1.0, colour="mutedtext")
        words(c, x + w / 2, 6.35, name)
        words(c, x + w / 2, 5.9, f"$\\mathrm{{Pr}} = {value}$")
        words(c, x + w / 2, 5.0, f"{'thicker' if cold > 1 else 'thinner'}: {cold:.2g} times", colour=HEAT)
    words(c, 3.4, 0.95, "slow water or air: the push is felt", colour=MOMENTUM)
    words(c, 9.9, 0.95, "warm: the heat has come here", colour=HEAT)
    assert [round(p ** (-1 / 3), 2) for _, p, _ in FLUIDS] == [1.12, 0.52, 0.1]
    says(c, 13.2, 0.3, "computed")
