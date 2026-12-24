"""F5, Chapter 10, for a question: the chances of 12 to 24 copies left, with their values."""

from _f5_10 import FINE, Frame, chances, page

from chb.figlib import WIDE, figure


@figure("f5-10-check-how-often", size=(WIDE, 2.4), kind="graph",
        alt="Bars for 12 to 24 copies left, each with its chance in percent: 8.1, 11.2, 13.5, 14.4, 13.5, 11.2, 8.1, 5.1, 2.8, 1.3, 0.5, 0.2 and 0.1.")
def bars(c):
    page(c, WIDE, 2.4)
    f = Frame(c, (0.7, 1.05, 10.65, 5.4), (11.4, 24.6), (0, 16), range(12, 25), (0, 5, 10, 15), xlabel="copies left (fewer than 12 are not drawn)", ylabel="percent")
    exact = [round(100 * x, 1) for x in chances()]
    assert exact[12:25] == [8.1, 11.2, 13.5, 14.4, 13.5, 11.2, 8.1, 5.1, 2.8, 1.3, 0.5, 0.2, 0.1]
    for j in range(12, 25):
        f.bar(j, 100 * chances()[j], 0.72, color="muted", width=0.6, fill="#DBEAFE")
        x, y = f(j, exact[j])
        c.text((x, y + 0.24), f"{exact[j]:.1f}", size=FINE)
