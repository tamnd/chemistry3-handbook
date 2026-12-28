"""P8, Chapter 10, fig:stl-small-turns-blue. The fourth power of the colour."""

from _p8_10 import BLUE, STRUT, Paper, dot, grains, page, says, tint, words

from chb.figlib import figure


@figure("p8-10-small-turns-blue", size=(5.3, 3.0), kind="graph", aspect="auto",
     alt="A curve falls from 7 at 400 nm in the violet to below 1 at 700 nm in the red. Marks stand at 4.4 for 450 nm and 1 for 650 nm. Under the axis stand the names of the colours.")
def small_turns_blue(c):
    page(c, 5.3, 3.0)
    p = Paper(c, (1.7, 12.7), (2.1, 6.7), (390, 710), (0, 8))
    p.bottom([400, 450, 500, 550, 600, 650, 700], "", grid=True)
    p.left([0, 2, 4, 6, 8], "light turned aside", grid=True)
    for a, b, n, col in ((400, 435, "violet", "#7C3AED"), (435, 495, "blue", "#2563EB"), (495, 565, "green", "#16A34A"), (565, 590, "", "#EAB308"), (590, 620, "", "#F97316"), (620, 700, "red", "#DC2626")):
        u, v = p.at(a, 0), p.at(b, 0)
        c.polygon([(u[0], 0.95), (v[0], 0.95), (v[0], 1.2), (u[0], 1.2)], fill=tint(col, 0.25), color=None, width=0)
        if n:
            words(c, (u[0] + v[0]) / 2, 0.65, n, size="small")
    p.curve(lambda w: (650 / w) ** 4, 390, 710, color=BLUE, width=2.2)
    for w, n in ((450, "4.4"), (650, "1")):
        q = p.at(w, (650 / w) ** 4)
        dot(c, q, "square", BLUE)
        c.text((q[0] + 0.2, q[1] + 0.25), STRUT + n, pos="right", gap=0)
    words(c, 8.85, 0.65, "wavelength, nm", size="small")
    says(c, 13.2, 7.35, "computed for grains far smaller than the wave")
