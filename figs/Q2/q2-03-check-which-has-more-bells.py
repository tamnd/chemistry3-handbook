"""Q2, Chapter 3, fig:bas-more-bells. Two copies of one function for the check question."""
from _q2_03 import FULL, INK, PM, STRUT, WAVE, copy_of, figure, frame, np, page


@figure("q2-03-check-which-has-more-bells", size=(FULL * 0.95, 2.15), aspect="auto", kind="graph",
        alt="Two graphs, A and B, each with the function of hydrogen dashed and one copy solid, from 0 to 250 pm. At the nucleus copy A reaches 0.69 and copy B 0.80 of the height of the function.")
def more(c):
    page(c, FULL * 0.95, 2.15)
    r = np.linspace(0, 250, 300)
    for k, (name, n) in enumerate((("A", 2), ("B", 3))):
        f = frame(c, (0, 255), (0, 1.05), (0.95 + 6.5 * k, 1.05, 6.05 + 6.5 * k, 5.0))
        f.axes("", "", grid=True, xticks=[0, 50, 100, 150, 200, 250], yticks=[0, 0.5, 1.0], yticklabels=["0", "0.5", "1"])
        c.curve([f(a, b) for a, b in zip(r, copy_of(n, r / PM), strict=True)], color=WAVE, width=1.7)
        c.curve([f(a, b) for a, b in zip(r, np.exp(-r / PM), strict=True)], color=INK, width=1.3, dash="dashed")
        c.text(f(200, 0.85), STRUT + name, size="Large")
        c.text((3.5 + 6.5 * k, 0.25), STRUT + "distance from the nucleus, pm")
