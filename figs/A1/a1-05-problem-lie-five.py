"""A1, Chapter 5, fig:abt-lie. A page from a notebook: the readings of three runs and the volumes that the page claims."""

from _a1_05 import INK, STRUT, page

from chb.figlib import FULL, figure

RUNS = (("1", 0.35, 24.97), ("2", 0.10, 24.80), ("3", 1.20, 25.84))
assert [round(b - a, 2) for _, a, b in RUNS] == [24.62, 24.70, 24.64]
PEN = "#1E3A8A"


@figure("a1-05-problem-lie-five", size=(4.0, 2.2), aspect="auto", kind="drawing",
        alt="A lined page with a red margin. Run 1: before 0.35, after 24.97, used 24.62. Run 2: before 0.10, after 24.80, used 24.62. Run 3: before 1.20, after 25.84, used 24.62.")
def lie(c):
    page(c, 4.0, 2.2)
    c.polygon([(0.1, 0.1), (10.0, 0.1), (10.0, 5.45), (0.1, 5.45)], fill="#FFFDF5", color="#B8B2A0", width=0.9)
    for k in range(6):
        c.segment((0.1, 0.65 + 0.8 * k), (10.0, 0.65 + 0.8 * k), color="#CFDDEA", width=0.7)
    c.segment((1.0, 0.1), (1.0, 5.45), color="#E29A9A", width=0.8)
    c.text((1.25, 4.98), STRUT + "Burette, in mL. The base has 0.1000 mol/L.", pos="right", color=PEN, gap=0)
    xs = (1.9, 4.2, 6.4, 8.7)
    for x, word in zip(xs, ("run", "before", "after", "used"), strict=True):
        c.text((x, 4.15), STRUT + word, color=INK)
    for k, (run, a, b) in enumerate(RUNS):
        for x, t in zip(xs, (run, f"{a:.2f}", f"{b:.2f}", "24.62"), strict=True):
            c.text((x, 3.35 - 0.8 * k), STRUT + t, color=PEN)
