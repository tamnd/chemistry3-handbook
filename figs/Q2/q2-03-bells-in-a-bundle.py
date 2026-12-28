"""Q2, Chapter 3, fig:bas-bundle. The innermost function of oxygen in 6-31G: six bells tied together. Data: data/Q2/set-trials, exponents.csv."""
from _q2_03 import FULL, HF, INK, PM, STRUT, WAVE, bell, box, card, figure, frame, lines, np, page, table


@figure("q2-03-bells-in-a-bundle", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Left, six thin bell curves of different widths and their sum, a thick red curve, against the distance from the oxygen nucleus from 0 to 40 pm. Middle, the six exponents 5484.7, 825.2, 188.0, 53.0, 16.9 and 5.8 in a box. "
            "Lines lead from all six to one knob with the words: one weight.")
def bundle(c):
    page(c, FULL, 2.75)
    b = [(float(r["exponent"]), float(r["weight"])) for r in table("set-trials", "exponents") if (r["set"], r["atom"], r["kind"], r["function"]) == ("6-31g", "O", "s", "1")]
    assert len(b) == 6
    f = frame(c, (0, 41), (0, 14.5), (0.75, 1.1, 6.6, 6.1))
    f.axes("", "", grid=True, xticks=[0, 10, 20, 30, 40], yticks=[0, 5, 10])
    r = np.linspace(0, 41, 300)
    for g, w in b:
        c.curve([f(x, y) for x, y in zip(r, w * bell(g, r / PM), strict=True)], color=HF, width=0.9)
    c.curve([f(x, y) for x, y in zip(r, sum(w * bell(g, r / PM) for g, w in b), strict=True)], color=WAVE, width=1.8)
    c.text((0.1, 6.6), STRUT + "height of the function", pos="right", gap=0)
    c.text((3.7, 0.25), STRUT + "distance from the nucleus, pm")
    lines(c, *f(9, 9.5), "the sum of all six", pos="right", color=WAVE)
    lines(c, *f(16.5, 4.6), "six bells", pos="right", color=HF)
    card(c, 7.5, 1.0, 9.75, 6.1, color=HF)
    c.text((8.62, 6.55), STRUT + "exponents")
    for i, (g, _) in enumerate(b):
        y = 5.6 - 0.82 * i
        c.text((8.62, y), STRUT + (f"{g:.1f}"))
        c.segment((9.75, y), (10.9, 3.55), color="muted", width=0.8)
    box(c, 10.95, 2.95, 13.2, 4.15, "one weight", color=INK)
    lines(c, 12.07, 2.45, "six bells,", "one function", color="muted")
