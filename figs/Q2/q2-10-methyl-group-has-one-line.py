"""Q2, Chapter 10, fig:irn-methyl. The CH3 group of ethanol with three shifts, and the one line."""

from _q2_10 import FULL, GREY, HYBRID, MEASURED, SMALL, arrow, atoms, dist3, frame, molecule, np, page, place_names, sigma, tms, words

from chb.figlib import figure


@figure("q2-10-methyl-group-has-one-line", size=(FULL, 2.6), kind="molecule-3d",
        alt="Left ethanol in its anti shape, the three hydrogen atoms of the CH3 group have the numbers 1, 2 and 3. Right a scale of proton shifts: 1 stands at one "
            "place, 2 and 3 together at another, and an arrow brings all to the one line of the mean. The measured line stands at 1.25.")
def fig(c):
    page(c, FULL, 2.6)
    a = atoms("ethanol-anti")
    t = frame("ethanol-anti", 0, 1, 2)
    b = [(s, tuple(float(v) for v in t @ np.array(p))) for s, p in a]
    spot = molecule(c, b, (3.1, 3.4), scale=1.15, turn=-28, tilt=16, size=0.9)
    ref = tms(symbol="H")
    s = [ref - v for _, v in sigma("ethanol-anti")]
    h = [i for i, n in enumerate(place_names("ethanol-anti")) if n == "H of CH3"]
    plane = max(h, key=lambda i: dist3(a[i][1], a[2][1]))
    h = [plane] + [i for i in h if i != plane]
    for n, i in enumerate(h):
        words(c, *spot[i], str(n + 1), size=SMALL)
    values = [s[i] for i in h]
    mean = sum(values) / 3
    lo = 0.5 * int(min([*values, 1.25]) / 0.5)
    hi = lo + 0.5 * (int((max([*values, 1.25]) - lo) / 0.5) + 1)

    def x(v):
        return 7.3 + 5.5 * (hi - v) / (hi - lo)
    c.segment((7.3, 1.35), (12.8, 1.35), width=0.9)
    k = lo
    while k < hi + 1e-9:
        c.segment((x(k), 1.35), (x(k), 1.25), width=0.8)
        words(c, x(k), 1.0, f"{k:g}", size=SMALL)
        k += 0.25
    words(c, 10.05, 0.4, "proton shift / ppm")
    side = (values[1] + values[2]) / 2
    for v, name, high in ((values[0], "1", 0.7), (side, "2, 3", 1.4)):
        c.segment((x(v), 4.0), (x(v), 4.0 + high), color=HYBRID, width=1.8)
        words(c, x(v), 4.0 + high + 0.28, name, color=HYBRID, size=SMALL)
        arrow(c, (x(v), 3.9), (x(mean), 3.15), color=HYBRID, width=0.8)
    c.segment((7.3, 4.0), (12.8, 4.0), color=GREY, width=0.4)
    c.segment((x(mean), 1.35), (x(mean), 3.05), color=HYBRID, width=2.4)
    c.segment((x(1.25), 1.35), (x(1.25), 2.4), color=MEASURED, width=2.4)
    right = 1.25 < mean
    words(c, x(mean) + (-0.15 if right else 0.15), 2.7, "mean", pos="left" if right else "right", color=HYBRID, size=SMALL)
    words(c, x(1.25) + (0.15 if right else -0.15), 1.9, "measured", pos="right" if right else "left", size=SMALL)
    words(c, 7.3, 6.25, "computed for a stiff group", pos="right", color=HYBRID, size=SMALL)
