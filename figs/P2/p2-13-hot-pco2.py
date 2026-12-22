"""P2, Chapter 13, fig:sea-hot-pco2. The carbon dioxide of the sea north of Hawaii beside the air at Mauna Loa."""

from _p2_13 import ACID, GAS, YEARS, column, line, table

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

SEA = column("pco2_uatm")
AIR = [(float(r["date"]), float(r["co2_ppm"])) for r in table("scripps-o2-mlo", "monthly.csv") if r["co2_ppm"] != "nan"]
AIR = [p for p in AIR if p[0] < 2024]
YEARLY = [(int(r["year"]), float(r["co2_ppm"])) for r in table("scripps-o2-mlo", "yearly.csv") if int(r["year"]) < 2024]
S, S0, SE, _ = line(YEARS, SEA)
A, A0, AE, _ = line([y for y, _ in YEARLY], [v for _, v in YEARLY])
assert (round(S, 2), round(SE, 2)) == (1.98, 0.07) and (round(A, 2), round(AE, 2)) == (2.09, 0.03)


@figure("p2-13-hot-pco2", size=(FULL, 3.2), kind="graph", aspect="auto",
        alt="Two rising bands from 1988 to 2024. The air at Mauna Loa goes from 355 to 421 with small regular teeth. The sea water north of "
            "Hawaii goes from 325 to 394 with a wide yearly scatter. The sea lies below the air nearly all the time.")
def hot_pco2(c):
    f = pl.Frame(c, (1986, 2026), (290, 440), box=(1.3, 0.3, 13.2, 6.0))
    f.axes("\\text{year}", "\\text{carbon dioxide (ppm for the air, µatm for the sea)}", xticks=(1990, 2000, 2010, 2020),
           yticks=(300, 350, 400))
    c.path([f(*p) for p in AIR], color=ACID, width=0.9)
    c.points(f.pts(YEARS, SEA), color=GAS, r=1.4)
    f.curve(lambda x: S0 + S * x, 1988, 2024.5, color=GAS, width=1.5)
    c.text(f(1999, 392), "the air at Mauna Loa", pos="center", color=ACID)
    c.text(f(2016, 337), "the sea north of Hawaii", pos="center", color=GAS)
