"""A3, Chapter 8, fig:ppr-bend. Darkness 1 - R against the amount, from Kubelka and Munk with K/S = 0.2 for one unit."""

from _a3_08 import FIRST, GREY, math, model, np, oval, page, plot, spot, words

from chb.figlib import FULL, figure

H = 3.2
dark = lambda m: math.sqrt((1 + 0.2 * m) ** 2 - 1) - 0.2 * m


@figure("a3-08-area-of-a-spot", size=(FULL, H), kind="graph",
        alt="Darkness 1 - R from 0 to 1 against the amount from 0 to 8. The curve rises steeply and bends: 0.46 at 1, 0.58 at 2, 0.70 at 4 and 0.80 at 8. A dashed "
            "straight line through 0 and the point at 1 leaves the picture at 2.")
def bend(c):
    page(c, FULL, H)
    f = plot(c, (1.5, 1.35, 12.6, 7.0), (0, 8.4), (0, 1), range(9), (0, 0.2, 0.4, 0.6, 0.8, 1), "amount in the spot", r"darkness $1 - R$")
    c.path([spot(f, m, dark(m)) for m in (8.2 * np.linspace(0, 1, 120) ** 2)], color=FIRST, width=2.0)
    c.segment(spot(f, 0, 0), spot(f, 1 / dark(1), 1), color=GREY, width=1.3, dash="dashed")
    p = spot(f, 2.3, 0.93)
    words(c, p[0], p[1], "what one might expect", "mutedtext", "right")
    for m in (1, 2, 4, 8):
        q = spot(f, m, dark(m))
        c.circle(q, 0.09, fill=FIRST, color=FIRST, width=0.5)
        words(c, q[0] + 0.1, q[1] - 0.4, f"{dark(m):.2f}", FIRST, "right" if m < 8 else "center")
        oval(c, q[0], spot(f, 0, 0.12)[1], 0.32, 0.29, FIRST, 1 - dark(m))
    model(c, 12.9, 7.55)
