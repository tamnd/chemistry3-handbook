"""O3, Chapter 10, fig:may-race. The share of the cation with E = 0 that chloride catches in 80 % ethanol."""

from _o3_10 import GREY, OUT, PURPLE, lgk, math, page, plot, spot, tint, words

from chb.figlib import FULL, figure

H = 2.9
KC, KS = 10 ** lgk("chloride", 0.0), 10 ** lgk("80 % ethanol", 0.0)


def share(lg):
    return 100 * KC * 10 ** lg / (KC * 10 ** lg + KS)


@figure("o3-10-who-wins-the-cation", size=(FULL, H), kind="graph",
        alt="A curve like an S: the share that chloride catches against its concentration on a scale of powers of ten. It is 12 percent at 0.001 mol/L, 50 at 0.0076, 57 at 0.010 "
            "and 93 at 0.10 mol/L.")
def race(c):
    page(c, FULL, H)
    f = plot(c, (1.4, 1.25, 12.4, 6.2), (-4, 0), (0, 100), (-4, -3, -2, -1, 0), (0, 25, 50, 75, 100), "chloride, in mol/L", "share for chloride, in percent",
             xlabels=("0.0001", "0.001", "0.01", "0.1", "1"))
    f.curve(share, -4, 0, color=PURPLE, width=1.6)
    even = math.log10(KS / KC)
    p = spot(f, even, 50)
    c.segment(p, spot(f, even, 0), color=GREY, width=0.8, dash="dashed")
    c.segment(p, spot(f, -4, 50), color=GREY, width=0.8, dash="dashed")
    words(c, p[0] + 0.15, p[1] - 1.9, f"equal at {10 ** even:.4f}", GREY, "right")
    for x in (-2, -1):
        q = spot(f, x, share(x))
        c.circle(q, 0.1, fill=PURPLE, color=PURPLE, width=0.5)
        words(c, q[0] + 0.2, q[1] - 0.3, f"{share(x):.0f}", PURPLE, "right")
    words(c, 10.6, 2.6, "chloride", PURPLE)
    words(c, 3.2, 5.0, "the solvent", OUT)
    c.segment(spot(f, -4, 100), spot(f, 0, 100), color=tint(GREY, 0.4), width=0.7)
