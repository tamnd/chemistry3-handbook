"""O3, Chapter 10, fig:may-mixtures. Nine mixtures of water and ethanol and the half-life of one cation. Still picture of interactive/water-share-slider."""

from _o3_10 import GREY, IN, OUT, clock, dots, math, number_box, page, partner, plot, spot, time, words
from _o3_10 import at as lg

from chb.figlib import FULL, figure

H = 2.9
E, SHOWN = -4.72, 80
MIX = {0: "water", 100: "ethanol"} | {p: f"{p} % ethanol" for p in (10, 20, 40, 50, 60, 80, 90)}
LIFE = {p: time(lg(partner(m, m if p == 0 else "itself"), E)) for p, m in sorted(MIX.items())}


@figure("o3-10-water-share-slider", size=(FULL, H), kind="graph",
        alt="Nine points of the half-life against the share of ethanol, on a scale of powers of ten. It falls from 0.26 s in water to 15 ms in 80 percent ethanol and 2.5 ms in "
            "ethanol. A box shows the two numbers of the 80 percent mixture.")
def mixtures(c):
    page(c, FULL, H)
    f = plot(c, (1.5, 1.25, 8.9, 6.2), (0, 100), (-3, 0), range(0, 101, 20), (-3, -2, -1, 0), "ethanol by volume, in percent", r"half-life of the cation with $E = -4.72$",
             ylabels=(r"1\ \mathrm{ms}", r"10\ \mathrm{ms}", r"0.1\ \mathrm{s}", r"1\ \mathrm{s}"))
    pts = [(p, math.log10(t)) for p, t in LIFE.items()]
    c.path(f.pts(*zip(*pts, strict=True)), color=GREY, width=0.8, dash="dashed")
    dots(c, f, pts, IN, 0.1)
    p = spot(f, SHOWN, math.log10(LIFE[SHOWN]))
    c.circle(p, 0.2, color=OUT, width=1.4)
    n, s = partner("80 % ethanol", "itself")
    number_box(c, 11.3, 4.0, 3.7, 2.6, [r"80\,\% ethanol", f"$N = {n:.2f}$", f"$s_\\mathrm{{N}} = {s:.2f}$", f"half after {clock(LIFE[SHOWN])}"], OUT, line=0.52)
    words(c, 1.6, 5.55, clock(LIFE[0]), IN, "right")
    words(c, 8.85, 1.75, clock(LIFE[100]), IN, "left")
