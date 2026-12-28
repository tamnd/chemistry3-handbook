"""Q2, Chapter 3, fig:bas-lies. The rule of the cube on the HF energies of water: three lines through two rungs each, and the band of the true end. Data: data/Q2/water-ladder."""
from _q2_03 import BACK, BAD, DUNNING, FULL, GOOD, HF, HYBRID, INK, STRUT, computed, figure, frame, ladder, num, page, tint


@figure("q2-03-limit-that-lies", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Three open circles for the HF energy of water on the rungs T, Q and 5, against one over X to the third power, and three lines through two neighbouring rungs each. The lines go on to the left edge and end in three "
            "squares below a green band, in which the true end lies.")
def lies(c):
    page(c, FULL, 3.1)
    data = {n: ladder()[b][1] for n, b in enumerate(DUNNING, 2)}
    f = frame(c, (0, 0.044), (-76.0725, -76.0545), (1.9, 1.1, 13.0, 7.0))
    x0, _ = f(0, -76.0676)
    low, high = (f(0, e)[1] for e in (-76.06817, -76.06705))
    c.polygon([(x0, low), (13.0, low), (13.0, high), (x0, high)], color=GOOD, fill=tint(GOOD, 0.8), width=0.3, layer=BACK)
    f.axes("", "", grid=False, xticks=[1 / 27, 1 / 64, 1 / 125, 0], xticklabels=["1/27", "1/64", "1/125", "0"], yticks=[-76.070, -76.065, -76.060, -76.055],
           yticklabels=["−76.070", "−76.065", "−76.060", "−76.055"])
    for n, colour, dash, words in ((2, BAD, "solid", "D and T"), (3, HYBRID, "dashed", "T and Q"), (4, INK, "dotted", "Q and 5")):
        a, b = n ** 3, (n + 1) ** 3
        end = (b * data[n + 1] - a * data[n]) / (b - a)
        slope = (data[n] - end) * a
        c.segment(f(0, end), f(0.043 if n == 2 else 1 / a, end + slope * (0.043 if n == 2 else 1 / a)), color=colour, width=1.3, dash=dash)
        x, y = f(0, end)
        c.polygon([(x - 0.1, y - 0.1), (x + 0.1, y - 0.1), (x + 0.1, y + 0.1), (x - 0.1, y + 0.1)], color=colour, fill="white", width=1.1)
        k = {4: 0, 2: 1, 3: 2}[n]
        c.segment((7.6, 2.25 - 0.42 * k), (8.6, 2.25 - 0.42 * k), color=colour, width=1.3, dash=dash)
        c.text((8.7, 2.25 - 0.42 * k), STRUT + f"through {words}: {num(end, 4)}", pos="right", gap=0, color=colour)
    for n in (3, 4, 5):
        computed(c, f(1 / n ** 3, data[n]), HF, r=2.8)
        x, y = f(1 / n ** 3, data[n])
        c.text((x - 0.15, y + 0.4), STRUT + f"cc-pV{'5' if n == 5 else 'DTQ'[n - 2]}Z", pos="left", gap=0, color=HF)
    c.text((12.9, (low + high) / 2), STRUT + "here lies the end", pos="left", gap=0, color=GOOD)
    c.text((0.05, 7.5), STRUT + r"HF energy of water, $E_\mathrm{h}$", pos="right", gap=0)
    c.text((7.5, 0.25), STRUT + r"$1/X^3$")
