"""O2, Chapter 5, fig:acy-half-lives. Eight half-lives in water of pH 7 at 25 °C on a line of powers of ten, after Mabey and Mill 1978."""

import math

from _o2_05 import YEAR, page, scale, seconds, shape, words

from chb.figlib import FULL, figure

H = 3.55
#        record, name in the table, side of the line, words for the time, shift of the drawing
ITEMS = (("methyl-dichloroacetate", "methyl dichloroacetate", 1, "38 minutes", 0.95), ("methyl-chloroacetate", "methyl chloroacetate", -1, "14 hours", 0.0),
         ("phenyl-acetate", "phenyl acetate", 1, "38 days", 0.0), ("ethyl-acetate", "ethyl acetate", -1, "2 years", 0.0),
         ("propan-2-yl-acetate", "propan-2-yl acetate", 1, "8.4 years", 0.1), ("tert-butyl-acetate", "tert-butyl acetate", -1, "140 years", 0.0),
         ("acetamide", "acetamide", 1, "3,950 years", 0.0), ("n-methylethanamide", "N-methylacetamide", -1, "38,000 years", -0.35))
NAME = {"methyl-dichloroacetate": "methyl dichloroacetate", "tert-butyl-acetate": r"\textit{tert}-butyl acetate"}
UNIT = {"minutes": 60, "hours": 3600, "days": 86400, "years": YEAR}


@figure("o2-05-half-lives-on-a-line", size=(FULL, H), aspect="auto", kind="graph",
        alt="A line of powers of ten from a quarter of an hour to 100,000 years with eight half-lives. From left to right: methyl dichloroacetate 38 minutes, methyl "
            "chloroacetate 14 hours, phenyl acetate 38 days, ethyl acetate 2 years, propan-2-yl acetate 8.4 years, tert-butyl acetate 140 years, acetamide "
            "3,950 years, N-methylacetamide 38,000 years. Skeletal formulas stand beside the marks. The two amides are in brown.")
def clock(c):
    page(c, FULL, H)
    y = 4.55
    lo, hi = 3.0, 12.6
    at = scale(c, 0.35, 13.1, y, lo, hi)
    for t, s in (("hour", 3600), ("day", 86400), ("year", YEAR), ("100 years", 100 * YEAR), ("10,000 years", 1e4 * YEAR)):
        c.segment((at(math.log10(s)), y - 0.14), (at(math.log10(s)), y + 0.14), color="muted", width=1.4)
    for k, (rec, name, side, said, shift) in enumerate(ITEMS):
        t = seconds(name)
        number, unit = said.split()
        assert abs(t / UNIT[unit] / float(number.replace(",", "")) - 1) < 0.04, (name, t / UNIT[unit])
        ink = "#B45309" if "amide" in name else "accent"
        x = at(math.log10(t))
        c.segment((x, y), (x, y + 0.85 * side), color=ink, width=1.0)
        c.point((x, y), color=ink, r=2.6)
        words(c, x + shift, y + 1.12 * side, said, ink)
        shape(c, rec, x + shift, y + 2.35 * side, bond=0.46)
        words(c, x + shift, y + 3.75 * side, NAME.get(rec, name))
    # the names of the unit marks stand on the other side of the line
    for t, s, side in (("1 hour", 3600, -1), ("1 day", 86400, 1), ("1 year", YEAR, 1), ("100 years", 100 * YEAR, 1), ("10,000 years", 1e4 * YEAR, 1)):
        words(c, at(math.log10(s)) + (0.55 if t == "10,000 years" else 0), y + 0.36 * side, t, "muted")
