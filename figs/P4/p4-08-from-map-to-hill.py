"""P4, Chapter 8, fig:pas-from-map-to-hill. The best way on the map, and the same way pulled straight."""

from _p4_08 import FULL, INK, PASS, WAY, WAY_A, WAY_B, WAY_E, WAY_S, frame, np, on_the_way, page, text, the_map

from chb.figlib import figure

H = 2.85
LETTERS = (("A", -120, "above"), ("B", -40, "above"), ("C", 0, "above right"), ("D", 40, "right"), ("E", 120, "right"))


@figure("p4-08-from-map-to-hill", size=(FULL, H), kind="energy-profile",
        alt="Left, the map with a green way from the right valley over the pass to the upper valley, and the letters A to E on it. Right, the energy against the length along the way, from minus 150 "
            "to 150 picometres. It rises from about zero at A over B to 41.6 at C, and falls over D to E in the same shape.")
def pull(c):
    page(c, FULL, H)
    f = frame(c, (50, 250), (50, 250), (0.75, 0.95, 6.05, 6.25))
    f.axes("", "", "", "", xticks=(100, 150, 200), yticks=(100, 150, 200, 250), grid=False, over=0.15)
    c.label((0.85, 6.7), r"b\;(\mathrm{pm})", pos="center")
    c.label((6.72, 0.95), r"a\;(\mathrm{pm})", pos="center")
    the_map(c, f, (10, 25, 40, 60, 100, 200, 300, 400), 60)
    on = (WAY_A < 248) & (WAY_B < 248)
    c.path([f(a, b) for a, b in zip(WAY_A[on], WAY_B[on], strict=True)], color=WAY, width=2.2)
    g = frame(c, (-150, 150), (0, 50), (7.6, 0.95, 11.9, 6.25))
    g.axes("", "E", "", r"\mathrm{kJ/mol}", xticks=(-100, 0, 100), yticks=(0, 10, 20, 30, 40, 50), over=0.2)
    text(c, 11.5, 0.2, "length along the way (pm)", INK, "left", gap=0)
    keep = np.abs(WAY_S) <= 150
    g.curve((WAY_S[keep], WAY_E[keep]), color=WAY, width=2.0)
    for name, s, pos in LETTERS:
        a, b, e = on_the_way(s)
        k = PASS if s == 0 else INK
        for q, p in ((f(a, b), pos), (g(s, e), "above" if s == 0 else ("above left" if s < 0 else "above right"))):
            c.circle(q, 0.1, n=30, color=k, fill="white", width=1.4)
            c.text(q, name, pos=p, gap=4, color=k)
