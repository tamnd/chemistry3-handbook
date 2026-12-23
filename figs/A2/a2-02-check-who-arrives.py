"""A2, Chapter 2, fig:mas-who-arrives. Four arrival times and four ions for the question."""

from _a2_02 import FULL, GREY, MASS, STRUT, figure, flight, page, tint

TIMES = (("A", 20), ("B", 18), ("C", 28), ("D", 40))


@figure("a2-02-check-who-arrives", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="A time axis from 5 to 9 microseconds with four marks: A at 5.58, B at 5.88, C at 6.95 and D at 8.31. Below stand four "
            "cards with the ions: nitrogen with one charge and 28 u, water with one charge and 18 u, argon with one charge and 40 u, "
            "and argon with two charges and 40 u.")
def who(c):
    page(c, FULL, 2.3)
    x0, y = 0.8, 2.75
    at = lambda t: x0 + (t - 5) / 4 * 11.8
    c.arrow((x0, y), (13.2, y), color="ink", width=0.8)
    for t in range(5, 10):
        c.tick((at(t), y), (0, 1), length=5)
        c.text((at(t), y - 0.36), STRUT + str(t), color="mutedtext")
    c.text((at(8.5), y - 0.4), STRUT + r"time in \textmu s", color="mutedtext")
    for (name, _), mz in zip(TIMES, sorted((20, 18, 28, 40)), strict=True):
        t = flight(mz)
        c.segment((at(t), y), (at(t), y + 1.55), color=MASS, width=3.0)
        c.text((at(t), y + 1.85), STRUT + name, size="large")
        c.text((at(t) + (-0.12 if name == "A" else 0.12), y + 0.8), STRUT + f"{t:.2f}", pos="left" if name == "A" else "right", gap=1, color="mutedtext")
    for k, (ion, m) in enumerate(((r"N$_2^{\bullet+}$", 28), (r"H$_2$O$^{\bullet+}$", 18), ("Ar$^{+}$", 40), ("Ar$^{2+}$", 40))):
        x = 0.8 + 3.1 * k
        c.rounded_rect(x, 0.2, x + 2.6, 1.55, 0.12, color=GREY, width=0.9, fill=tint(GREY, 0.93))
        c.text((x + 1.3, 1.17), STRUT + ion, size="large")
        c.text((x + 1.3, 0.55), STRUT + f"{m} u", color="mutedtext")
