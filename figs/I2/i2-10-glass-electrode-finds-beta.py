"""I2, Chapter 10, fig:stb-glass-electrode. Zinc(II) with en: fifteen points of Bjerrum 1945 from data/I2/copper-ammonia-1931/extract/zinc-en.csv
and the curve of the three constants."""
import csv
from pathlib import Path

from _i2 import page
from _i2_10 import EN, Frame, mean, ten

from chb.figlib import FULL, figure

H = 2.9
TABLE = Path(__file__).resolve().parents[2] / "data/I2/copper-ammonia-1931/extract/zinc-en.csv"


@figure("i2-10-glass-electrode-finds-beta", size=(FULL, H), aspect="auto", kind="graph",
        alt="Fifteen points and a curve for the mean number of en on zinc. The curve climbs from 0 to 2 between 10 to the power of minus 7 and minus "
            "4, stays near 2 as far as minus 3, and climbs towards 3 at minus 1.")
def electrode(c):
    page(c, FULL, H)
    with open(TABLE, newline="", encoding="utf-8") as f:
        pts = [(-float(r["minus_log_free_en"]), float(r["held_for_each_zinc"])) for r in csv.DictReader(f)]
    assert len(pts) == 15 and max(abs(mean(EN["Zn"], 10 ** x) - n) for x, n in pts) < 0.08
    f = Frame(c, 1.5, 1.0, 13.0, 6.4, (-8, 0), (0, 3))
    f.axes(range(-8, 1), [0, 1, 2, 3], xname="free en in mol/L", yname="en on one zinc ion, in the mean", xl=[ten(k) for k in range(-8, 1)])
    f.curve(lambda x: mean(EN["Zn"], 10 ** x), color="#0F6868", width=1.9)
    f.dots(pts, r=0.1, fill="#B45309", color="white", width=0.8)
