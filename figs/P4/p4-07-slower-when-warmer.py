"""P4, Chapter 7, fig:hit-slower. The constant of 2NO + O2 against the temperature, and the model without a threshold."""

from _p4_07 import INK, MODEL, READY, WIDE, frame, label, math, page

from chb.figlib import figure

H = 2.65
def third(t):
    return 0.33 * math.exp(530 / t)                       # 1e-38 cm6/s, Atkinson 2004, page 1573, for 270 to 600 K
assert (round(third(270), 2), f"{third(600):.2f}") == (2.35, "0.80")


@figure("p4-07-slower-when-warmer", size=(WIDE, H), kind="graph",
        alt="The measured constant falls from 2.35 at 270 K to 0.80 at 600 K, in ten to the minus 38 centimetres to the sixth per second. The model without "
            "a threshold starts at the same point and rises with the square root of the temperature to 3.5.")
def slower_when_warmer(c):
    page(c, WIDE, H)
    f = frame(c, (250, 620), (0, 4), (1.45, 1.0, 10.0, 5.8))
    f.axes("T", "k", r"\mathrm{K}", r"10^{-38}\ \mathrm{cm^6\,s^{-1}}", xticks=(300, 400, 500, 600), yticks=(0, 1, 2, 3, 4), over=0.25)
    f.curve(third, 270, 600, color=READY, width=2.0)
    f.curve(lambda t: third(270) * math.sqrt(t / 270), 270, 600, color=MODEL, width=1.6, dash="dashed")
    c.point(f(270, third(270)), color=INK, r=2.4)
    label(c, *f(430, 1.42), "measured", READY)
    label(c, *f(420, 3.35), "balls without a threshold", MODEL, "center")
