"""A2, Chapter 5, fig:ifr-mass-against-note. The note against the reduced mass for three springs, computed."""

from _a2_05 import FULL, INFRARED, WIDTH, np, page, pencil, ph, reduced, text

from chb.figlib import figure

H = 3.1
MARKS = (("O-H", 770, "O", "H", -0.42, 0.12), ("C-H", 500, "C", "H", -0.42, -0.12), ("C-D", 500, "C", "D", 0.45, 0.18), ("C=O", 1200, "C", "O", 0.1, 0.5), ("C-O", 500, "C", "O", 0.1, 0.33))


@figure("a2-05-mass-against-note", size=(FULL, H), kind="graph",
        alt="Three falling curves of the wavenumber against the reduced mass, for 500, 1000 and 1500 newtons per metre. All are steep below 2 and nearly flat above 5. O-H, C-H and C-D lie at the steep left end, C=O and C-O at the right.")
def note(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 9), (0, 5000), box=(1.4, 1.2, WIDTH - 2.0, 7.1))
    f.axes("", "", xticks=range(10), yticks=range(0, 5001, 1000))
    text(c, (1.4 + WIDTH - 2) / 2, 0.35, "reduced mass in u", size="small")
    text(c, 0.1, 7.6, "wavenumber in cm$^{-1}$", pos="right", gap=0, size="small")
    for k, dash in ((500, "solid"), (1000, "dashed"), (1500, "dotted")):
        a = max(0.75, k / (5000 / 130.28) ** 2)
        xs = np.linspace(a, 9, 300)
        c.path([f(x, pencil(k, x)) for x in xs], color=INFRARED, width=1.5, dash=dash)
        text(c, *f(9, pencil(k, 9)), f"{k} N/m", pos="right", gap=5)
    for name, k, a, b, dx, dy in MARKS:
        m = reduced(a, b)
        p = f(m, pencil(k, m))
        c.circle(tuple(p), 0.07, n=30, color="ink", fill="white", width=1.0)
        text(c, p[0] + dx, p[1] + dy, name)
