"""F3, Chapter 9, fig:fit-ammonia-bow. The pKa of the ammonium ion against the temperature, and what the best line leaves over."""

from _f3_09 import REST, dots, drops, fit, frame, near, rows, straight

from chb.figlib import FULL, figure

TABLE = rows("P2", "bates-pinching-1949", "extract", "table-3.csv")
T, P = [float(r["t_C"]) for r in TABLE], [r["pKa"] for r in TABLE]
F = fit(T, P)
THOUSANDTHS = [1000 * d for d in F.d]
assert F.n == 11 and near(F.r2, 0.998, 3) and near(THOUSANDTHS[0], 39, 0) and near(THOUSANDTHS[-1], 39, 0)
assert near(min(THOUSANDTHS), -26, 0) and max(float(r["u_pKa"]) for r in TABLE) <= 0.0012


@figure("f3-09-ammonia-bow", size=(FULL, 2.6), panels=2, cols=2, kind="graph",
        alt="Left: eleven values of the pKa of the ammonium ion fall from 10.08 at 0 degrees to 8.54 at 50 degrees, close to a "
            "straight line. Right: the residuals in thousandths form a bow that is open to the top, from 39 at 0 degrees "
            "down to -26 at 25 degrees and up to 39 at 50 degrees.")
def ammonia_bow(c, r):
    f = frame(c, (0, 52), (8.4, 10.2), (0, 0, 5.8, 4.2), x="t", y=r"\mathrm{p}K_\mathrm{a}", xunit="°C", xticks=(0, 10, 20, 30, 40, 50),
              yticks=(8.5, 9, 9.5, 10), xat=8.4)
    straight(f, F.a, F.b, 0, 51.5)
    dots(f, T, F.y, r=2.2)
    c.caption = "values and line"
    g = frame(r, (0, 52), (-35, 47), (0, 0, 5.8, 4.2), x="t", y=r"10^3\,d", xunit="°C", xticks=(0, 10, 20, 30, 40, 50),
              yticks=(-20, 0, 20, 40), xat=-35)
    r.segment(g(0, 0), g(52, 0), width=0.8)
    drops(g, T, THOUSANDTHS, 0, 0, width=0.7)
    dots(g, T, THOUSANDTHS, color=REST, r=2.2)
    r.caption = "what is left"
