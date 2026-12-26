"""P5, Chapter 6, fig:nmd-mixed. Four dances of the chain H-C-C-O-H and the share of each bond in them."""

from _p5 import GREY, SHAKE, atom, page, says, tint
from _p5_06 import C12, O16, H, chain

from chb.figlib import figure

SPRINGS = (480.0, 450.0, 500.0, 760.0)
BONDS = (("C-H", "#0F766E"), ("C-C", GREY), ("C-O", "#7E22CE"), ("O-H", SHAKE))
DANCES = chain(SPRINGS, (H, C12, C12, O16, H))
assert [round(p) for p, _ in DANCES] == [736, 1370, 2970, 3693]
assert DANCES[3][1][3] > 0.995 and DANCES[2][1][0] > 0.985 and max(DANCES[0][1]) < 0.52


@figure("p5-06-from-alone-to-mixed", size=(5.3, 2.5), kind="graph",
        alt="On top the chain H-C-C-O-H. Under it four bars, one for each dance. At 3693 the whole bar belongs to the O-H bond, at 2970 to the C-H bond. At 1370 and at 736 the C-C bond and the C-O bond have one half each.")
def mixed(c):
    page(c, 5.3, 2.5)
    xs = [4.6 + 1.5 * k for k in range(5)]
    for (name, colour), a, b in zip(BONDS, xs, xs[1:], strict=False):
        c.segment((a, 5.6), (b, 5.6), color=colour, width=2.6)
        c.text(((a + b) / 2, 5.68), rf"\strut {name}", pos="above", size="small", color=colour, gap=1)
    for x, name in zip(xs, "HCCOH", strict=True):
        atom(c, x, 5.6, name)
    x0, wide = 3.2, 9.4
    for k, (place, shares) in enumerate(reversed(DANCES)):
        y = 4.45 - 0.86 * k
        c.text((x0 - 0.2, y), rf"\strut {place:.0f} cm$^{{-1}}$", pos="left", size="small", gap=0)
        x = x0
        for (name, colour), share in zip(BONDS, shares, strict=True):
            w = wide * float(share)
            if w > 0.02:
                c.polygon([(x, y - 0.3), (x + w, y - 0.3), (x + w, y + 0.3), (x, y + 0.3)], fill=tint(colour, 0.75), color=colour, width=0.8)
            if share > 0.2:
                c.text((x + w / 2, y), rf"\strut {name} {100 * float(share):.0f} \%", size="small")
            x += w
    says(c, 13.2, 0.35, "computed for a model with invented springs")
