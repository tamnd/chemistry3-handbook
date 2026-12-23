"""Q1, Chapter 12, fig:huc-order-against-length. Nine bonds: the order from the model against the measured length, and the line through them."""

from _q1_12 import CARBON, FULL, KINETIC, NAPH, chain, cloud, frame, np, page, ring

from chb.figlib import figure

# length in pm: CCCBDB for the molecules, the cell of graphite of 1975 for the last one
LENGTH = {"ethene": 133.9, "end of butadiene": 133.7, "middle of butadiene": 147.6, "benzene": 139.7, "n12": 137.0, "n23": 141.0, "n19": 142.0, "n910": 142.0, "graphite": 142.1}


def orders():
    b, n = cloud(4, chain(4), 4)[5], cloud(10, NAPH, 10)[5]
    m, p = 240, 0.0          # graphite: the mean of 2|1 + exp(ia) + exp(ib)| / 6 over a fine grid
    for i in range(m):
        t = 2 * np.pi * (np.arange(m) + 0.5) / m
        p += np.abs(1 + np.exp(1j * t[i]) + np.exp(1j * t)).sum()
    return {"ethene": 1.0, "end of butadiene": b[0, 1], "middle of butadiene": b[1, 2], "benzene": cloud(6, ring(6), 6)[5][0, 1], "n12": n[0, 1], "n23": n[1, 2],
            "n19": n[0, 9], "n910": n[4, 9], "graphite": p / m**2 / 3}


@figure("q1-12-order-against-length", size=(FULL, 3.1), kind="graph",
        alt="Nine points in a graph of length in picometres, 132 to 150, against bond order, 0.4 to 1. They fall along a straight line from 145 at order 0.45 to 132 at order 1. Ethene and "
            "the outer bond of butadiene are at the lower right. The middle bond of butadiene at 147.6 lies highest above the line.")
def line(c):
    page(c, FULL, 3.1)
    p = orders()
    x, y = np.array([p[k] for k in LENGTH]), np.array(list(LENGTH.values()))
    slope, start = np.polyfit(x, y, 1)
    assert round(start, 1) == 154.9 and round(slope, 1) == -22.7 and round(p["graphite"], 3) == 0.525, (start, slope, p)
    assert np.abs(y - start - slope * x).max() < 3
    f = frame(c, (0.4, 1.04), (131, 150), (1.6, 1.25, 12.6, 7.0))
    f.axes("p", r"\text{length}", "", r"\text{pm}", xticks=(0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0), yticks=(135, 140, 145, 150))
    t = np.array([0.4, 1.04])
    f.curve((t, start + slope * t), color="muted", width=1.3)
    for k in LENGTH:
        far = k == "middle of butadiene"
        f.point(p[k], LENGTH[k], color=KINETIC if far else CARBON, r=3.0)
    for k, words, side in (("ethene", "ethene", "above"), ("end of butadiene", "butadiene, at the end", "below left"), ("middle of butadiene", "butadiene, in the middle", "right"),
                           ("benzene", "benzene", "below left"), ("n12", "naphthalene, C1 to C2", "below left"), ("graphite", "graphite", "below left"), ("n23", "naphthalene", "above right")):
        c.text(tuple(f(p[k], LENGTH[k])), words, pos=side, gap=5, size="footnotesize")
