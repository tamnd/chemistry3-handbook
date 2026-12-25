"""O3, Chapter 10, fig:may-basic. Ten partners in water: N against the pKa of the acid that belongs to each."""

from _o3_10 import CENTRE, GREY, IN, OUT, page, partner, plot, rows, spot, words

from chb.figlib import FULL, figure

H = 3.4
# where the name stands beside its point: dx, dy, side
SIDE = {"hydroxide": (0.2, -0.05, "right"), "2,2,2-trifluoroethoxide": (0.2, 0, "right"), "4-methylphenoxide": (-0.2, 0.05, "left"), "propan-1-amine": (0.2, 0.12, "right"),
        "propan-2-amine": (-0.2, 0, "left"), "2-methylpropan-2-amine": (-0.1, -0.35, "center"), "ammonia": (-0.2, 0, "left"), "fluoride": (0.2, 0, "right"),
        "chloride": (0.2, 0, "right"), "bromide": (0.2, 0, "right")}


@figure("o3-10-basic-against-nucleophilic", size=(FULL, H), kind="graph",
        alt="Ten points in a cloud. Hydroxide is farthest to the right, at 14.0, with N = 10.47. 4-Methylphenoxide at 10.27 is higher, with 14.30. Three amines stand over each "
            "other at 10.7. Fluoride is lowest, with 7.70. Chloride and bromide are far to the left, with N above 10.")
def cloud(c):
    page(c, FULL, H)
    f = plot(c, (1.2, 1.25, 11.0, 7.65), (-12, 16), (6, 16), range(-12, 17, 4), range(6, 17, 2), r"p$K_\mathrm{a}$ of the acid that belongs to the partner", r"$N$ in water")
    for r in rows("bases"):
        name, x = r["partner"], float(r["pKa"])
        p = spot(f, x, partner(name)[0])
        ink = CENTRE if "amine" in name else OUT if name in ("hydroxide", "4-methylphenoxide") else IN if name in ("chloride", "bromide", "fluoride") else GREY
        c.circle(p, 0.1, fill=ink, color=ink, width=0.5)
        dx, dy, side = SIDE[name]
        words(c, p[0] + dx, p[1] + dy, name, ink, side)
    words(c, 1.4, 1.6, "weak bases", "mutedtext", "right")
    words(c, 10.8, 1.6, "strong bases", "mutedtext", "left")
