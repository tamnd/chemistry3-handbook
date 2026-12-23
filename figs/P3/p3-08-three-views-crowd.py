"""P3, Chapter 8, fig:fug-three-views. Carbon dioxide at 13.1 degrees, halfway along the flat piece."""

from _p3_08 import LIQUID, STRUT, WATER, bar, boil, rect

from chb.figlib import FULL, figure, particles


@figure("p3-08-three-views-crowd", size=(FULL, 2.5), aspect="auto", kind="three-views", panels=3,
        alt="Left: a glass tube with a clear liquid below, a gas above and a border between them. Middle: molecules of carbon dioxide, crowded together below and far "
            "apart above. Right: the chemical potential of the liquid equals that of the gas; 0.053 and 0.293 L for one mole at 48.6 bar.")
def views(see, do, symbols):
    particles.three_views(see, do, symbols, height=12.8)
    p, vl, vg = boil(286.25)
    assert (round(p, 1), round(vl, 3), round(vg, 3)) == (48.6, 0.053, 0.293)
    rect(see, 2.2, 0.7, 7.8, 12.0, WATER, None)
    see.path([(2.2, 12.4), (2.2, 0.7), (7.8, 0.7), (7.8, 12.4)], color="ink", width=1.0)
    bar(see, 5.0, 0.7, 10.6, 1.3, [(0.36, LIQUID), (0.64, "white")])
    rect(do, 1.0, 1.6, 9.0, 12.0, "white", "ink", 0.8)
    rect(do, 1.0, 1.6, 9.0, 5.6, LIQUID, None)
    do.segment((1.0, 5.6), (9.0, 5.6), color="ink", width=1.0)
    particles.fill(do, particles.Vessel((1.1, 1.7, 8.9, 5.9)), {"CO2": 18}, r=0.23, seed=5, state="liquid")
    particles.fill(do, particles.Vessel((1.1, 5.9, 8.9, 11.9)), {"CO2": 5}, r=0.23, seed=2, gap=0.9)
    rect(do, 1.0, 1.6, 9.0, 12.0, None, "ink", 1.0)
    particles.not_to_scale(do, (5, 0.75))
    symbols.text((5, 10.8), r"$\mu(\mathrm{gas})$", color="ink")
    symbols.text((5, 9.4), r"$=$")
    symbols.text((5, 8.0), r"$\mu(\mathrm{liquid})$", color="ink")
    symbols.segment((1.5, 6.7), (8.5, 6.7), color="muted", width=0.6)
    for y, t in ((5.6, r"$p = 48.6$ bar"), (4.1, r"$V_\mathrm{g} = 0.293$ L/mol"), (2.6, r"$V_\mathrm{l} = 0.053$ L/mol")):
        symbols.text((5, y), STRUT + t)
