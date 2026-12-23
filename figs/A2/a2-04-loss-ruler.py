"""A2, Chapter 4, fig:frg-loss-ruler. The pieces that leave most often, on one line from 1 to 81."""

from _a2_04 import FULL, GREY, LOST, exact, figure, page, tex, words

# place, words above the line, level, shift of the words
RADICAL = ((1, ("H",), 0, 0.05), (15, ("CH3",), 0, -0.1), (17, ("OH",), 1, 0.0), (29, ("CHO", "C2H5"), 1, -0.15), (31, ("CH3O",), 0, 0.17),
           (35, ("Cl",), 1, 0.15), (43, ("C3H7", "CH3CO"), 1, -0.05), (45, ("C2H5O", "CO2H"), 0, 0.42), (77, ("C6H5",), 0, -0.2), (79, ("Br",), 1, 0.15))
WHOLE = ((18, ("H2O",), -0.4), (28, ("CO", "C2H4"), 0.2), (42, ("C2H2O", "C3H6"), 0.3))
MASSES = {"CHO": "CHO", "CH3CO": "C2H3O", "CO2H": "CHO2"}


@figure("a2-04-loss-ruler", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A ruler from 0 to 85 with marks for the pieces that leave. Filled marks above the line are radicals: H at 1, CH3 at 15, OH at "
            "17, CHO and C2H5 at 29, CH3O at 31, Cl at 35 and 37, C3H7 and CH3CO at 43, C2H5O and CO2H at 45, C6H5 at 77, Br at 79 and "
            "81. Open marks below the line are whole molecules: water at 18, CO and ethene at 28, ketene and propene at 42.")
def ruler(c):
    page(c, FULL, 3.0)
    x = lambda m: 0.35 + m * 0.153
    base = 3.35
    c.rounded_rect(0.1, base - 0.28, 13.4, base + 0.28, 0.08, color=GREY, width=0.8, fill="#FEF3C7")
    for m in range(0, 85, 1):
        c.segment((x(m), base + 0.28), (x(m), base + (0.02 if m % 10 == 0 else 0.12 if m % 5 == 0 else 0.19)), color="ink", width=0.5)
    for m in range(0, 81, 10):
        c.text((x(m), base - 0.12), str(m), size="footnotesize", tick=True)
    for m, names, level, dx in RADICAL:
        top = base + 0.75 + 1.75 * level
        twins = {35: (35, 37), 79: (79, 81)}.get(m, (m,))
        for t in twins:
            c.segment((x(t), base + 0.28), (x(t), top), color=LOST, width=0.9)
            c.circle((x(t), base + 0.42), 0.085, color=LOST, fill=LOST)
        if len(twins) == 2:
            c.segment((x(m), top), (x(m + 2), top), color=LOST, width=0.9)
        for k, n in enumerate(reversed(names)):
            words(c, x(m) + dx, top + 0.58 + 0.42 * k, tex(n))
        words(c, x(m) + dx, top + 0.2, ", ".join(map(str, twins)), colour=LOST)
    for m, names, dx in WHOLE:
        low = base - 0.85
        c.segment((x(m), base - 0.28), (x(m), low), color=LOST, width=0.9)
        c.circle((x(m), base - 0.44), 0.095, color=LOST, fill="white", width=1.2)
        words(c, x(m), low - 0.22, str(m), colour=LOST)
        for k, n in enumerate(names):
            words(c, x(m) + dx, low - 0.62 - 0.42 * k, f"{tex(n)}, {exact(n):.4f}")
    for y, fill, t in ((1.75, LOST, "a radical, one bond cut"), (1.2, "white", "a whole molecule")):
        c.circle((9.0, y), 0.1, color=LOST, fill=fill, width=1.2)
        c.text((9.25, y), r"\strut " + t, pos="right")
