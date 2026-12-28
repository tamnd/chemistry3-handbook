"""M2, Chapter 8, fig:mse-check-metal. Two conductivities against the temperature: which one is the metal?"""

from _m2_08 import ANTI, BAND, FULL, K, figure, math, np, page, pl, say


@figure("m2-08-check-metal-or-not", size=(FULL, 2.4), kind="graph",
        alt="A graph of the conductivity against the temperature from 250 to 450 kelvin, each as a share of its value at 300 kelvin. Curve a falls slowly from 1.2 to 0.7. Curve b "
            "starts near zero, passes 1 at 300 kelvin and shoots up.")
def metal(c):
    page(c, FULL, 2.4)
    f = pl.Frame(c, (250, 450), (0, 5), box=(1.6, 1.2, 11.6, 5.3))
    f.axes(x="", y="", xticks=[250, 300, 350, 400, 450], yticks=[0, 1, 2, 3, 4, 5])
    ts = np.linspace(250, 450, 200)
    c.path([f(t, 300 / t) for t in ts], color=BAND, width=2.2)
    b = [(t, math.exp(-0.5 / (2 * K) * (1 / t - 1 / 300)) * 300 / t) for t in ts]
    b = [p for p in b if p[1] <= 5]
    c.path([f(*p) for p in b], color=ANTI, width=2.2)
    say(c, f(440, 0)[0], f(0, 1.05)[1], "a", color=BAND)
    say(c, f(b[-1][0], 0)[0] + 0.3, f(0, 4.7)[1], "b", color=ANTI)
    say(c, 0.6, 5.75, "conductivity, 1 at 300 K", pos="right")
    say(c, 6.6, 0.35, "temperature in K")
