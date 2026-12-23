"""P4, Chapter 5, fig:war-data-table. The five constants of 1921 and the value for the solid, on a logarithmic axis against the temperature."""

from _p4_05 import INK, N2O5, READY, SOLID, WIDE, dots, frame, math, page, text

from chb.figlib import figure

H = 2.7
lg = math.log10


@figure("p4-05-data-lab-table", size=(WIDE, H), kind="graph",
        alt="The constant on a logarithmic axis from ten to the minus 7 to ten to the minus 2 per second against the temperature. Five filled points climb from 3.4 times ten to the minus 5 at "
            "25 degrees to 4.9 times ten to the minus 3 at 65. An open ring at 0 degrees stands at 7.9 times ten to the minus 7.")
def table(c):
    page(c, WIDE, H)
    f = frame(c, (-5, 70), (-7, -2), (1.3, 0.95, 8.8, 5.9))
    f.axes("t", "k", r"^\circ\mathrm{C}", r"\mathrm{s}^{-1}", xticks=(0, 10, 20, 30, 40, 50, 60, 70), yticks=(-7, -6, -5, -4, -3, -2),
           yticklabels=tuple(f"$10^{{{p}}}$" for p in range(-7, -1)), over=0.25)
    dots(c, f, N2O5.t, [lg(k) for k in N2O5.k], INK, 2.3)
    c.circle(f(0, lg(SOLID)), 0.12, n=30, color=READY, fill="white", width=1.3)
    text(c, *f(0, lg(SOLID)), "solid, one run", READY, "right", gap=9, size="footnotesize")
    text(c, *f(45, lg(N2O5.k[2]) if N2O5.t[2] == 45 else -3.3), "gas, means", INK, "right", gap=10, size="footnotesize")
