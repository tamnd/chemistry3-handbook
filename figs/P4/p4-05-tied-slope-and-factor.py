"""P4, Chapter 5, fig:war-tied. The pairs of slope and ln A that fit the five constants of 1921 about equally well."""

from _p4_05 import INK, LINE, N2O5, READY, WARM, WIDE, frame, math, np, page, text, tint

from chb.figlib import FILL, figure

H = 3.2
E, UE, B, UB = N2O5.e, N2O5.ue, N2O5.fit.intercept, N2O5.fit.intercept_err
RHO = N2O5.xm * UE * 1e3 / 8.314462618 / UB                # the tie of the barrier and ln A
A = np.linspace(0, 2 * math.pi, 181)
S = math.sqrt(2.30)                                       # the leaf that holds 68 of 100 pairs, if the scatter is known
DOTS = ((102.0, math.log(2.7e13)), (105.0, math.log(8.3e13)))
assert round(RHO, 3) == 0.999
assert all(abs((b - B) - (e - E) * RHO * UB / UE) < 0.04 for e, b in DOTS)


@figure("p4-05-tied-slope-and-factor", size=(WIDE, H), kind="graph",
        alt="The logarithm of the factor from 30.4 to 32.6 against the activation energy from 101 to 106. The good pairs fill a thin leaf along a rising "
            "line. A dashed box from the two uncertainties is almost empty beside it. Two dots, at 102 and at 105, lie on the leaf.")
def tied(c):
    page(c, WIDE, H)
    f = frame(c, (101, 106.4), (30.4, 32.6), (1.1, 0.95, 8.4, 7.3))
    f.axes(r"E_\mathrm{a}", r"\ln A", r"\mathrm{kJ/mol}", "", xticks=range(101, 107), yticks=(30.5, 31, 31.5, 32, 32.5), over=0.25)
    box = [(E - UE, B - UB), (E + UE, B - UB), (E + UE, B + UB), (E - UE, B + UB)]
    c.path([f(*p) for p in box], closed=True, color=None, fill=tint(WARM, 0.88), layer=FILL)
    c.path([f(*p) for p in box], closed=True, color=WARM, width=0.9, dash="dashed")
    leaf = [f(E + S * UE * math.cos(a), B + S * UB * (RHO * math.cos(a) + math.sqrt(1 - RHO ** 2) * math.sin(a))) for a in A]
    c.path(leaf, closed=True, color=LINE, width=1.0, fill=tint(LINE, 0.55))
    for (e, b), w, pos in zip(DOTS, ("group 1", "group 2"), ("below right", "left"), strict=True):
        c.circle(f(e, b), 0.12, n=30, color=READY, fill=READY)
        text(c, *f(e, b), w, READY, pos, gap=8)
    text(c, *f(E + UE, B - UB), r"the box of the two $\pm$", WARM, "below", gap=4, size="footnotesize")
    c.circle(f(E, B), 0.07, n=24, color=INK, fill=INK)
    text(c, *f(E, B), "best pair", INK, "above left", gap=5, size="footnotesize")
    c.circle(f(E + UE, B - UB), 0.07, n=24, color=WARM, fill="white", width=1.0)
