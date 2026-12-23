"""P4, Chapter 9, fig:alo-who-is-a-good-partner. k0 with four partners, divided by the k0 of nitrogen."""

from _p4_09 import CURVE, FULL, GREY, SMALL, frame, math, page, text, tint

from chb.figlib import figure

H = 2.6
# the partner, its number, and the range of a fit; helium and water: atkinson2004; N2O5: our fit to ramsperger1930
WHO = ((r"helium", 0.5, None), (r"nitrogen", 1.0, None), (r"N$_2$O$_5$", 5.5, (5, 7)), (r"water", 10.0, None))
SAID = ("0.5", "1 by definition", "5 to 7, our fit", "about 10")


@figure("p4-09-who-is-a-good-partner", size=(FULL, H), kind="graph",
        alt="Four dots on an axis with powers of two and ten. Helium is at one half, nitrogen at 1, N2O5 at 5 to 7 with a bar for the range and water at about 10.")
def who(c):
    page(c, FULL, H)
    f = frame(c, (math.log10(0.3), math.log10(20)), (0, 5), (3.0, 1.15, 11.4, 6.1))
    ticks = (0.3, 0.5, 1, 2, 5, 10, 20)
    f.axes(r"k_0/k_0(\mathrm{N_2})", "", "", "", xticks=[math.log10(t) for t in ticks], xticklabels=[str(t) for t in ticks], yticks=(), over=0.3)
    c.segment(f(0, 0), f(0, 5), color="muted", width=0.7, dash="dashed")
    for i, ((name, v, band), said) in enumerate(zip(WHO, SAID, strict=True)):
        y = 0.8 + i
        x, yy = f(math.log10(v), y)
        text(c, 2.75, yy, name, GREY, "left", gap=0)
        if band:
            a, b = f(math.log10(band[0]), y), f(math.log10(band[1]), y)
            c.segment(a, b, color=tint(CURVE, 0.55), width=6)
        c.circle((x, yy), 0.12, n=40, color=CURVE, fill=CURVE if i != 1 else tint(CURVE, 0.6))
        right = v < 3
        text(c, x + (0.3 if right else -0.45), yy, said, CURVE, "right" if right else "left", gap=0, size=SMALL)
