"""P3, Chapter 4, fig:one-check-which-film. Four machines, one of them possible."""

from _p3_04 import BIG, bath, machine, page

from chb.figlib import FULL, figure

H = 2.55
BOXES = {"A": {"qc": 50, "qh": -50}, "B": {"qh": 100, "w": -100}, "C": {"qh": 100, "qc": -70, "w": -40}, "D": {"qh": 100, "qc": -75, "w": -25}}
SUMS = {k: sum(v.values()) for k, v in BOXES.items()}
assert [k for k, v in SUMS.items() if v] == ["C"]
assert {k: -v["w"] / v["qh"] for k, v in BOXES.items() if k == "D"} == {"D": 0.25}


@figure("p3-04-check-which-film", size=(FULL, H), kind="drawing",
        alt="Four machines between a hot and a cold bath. A: 50 joules go from the cold bath in, 50 out to the hot bath. B: 100 joules from the hot bath in, 100 "
            "joules of work out. C: 100 joules from the hot bath in, 40 joules of work and 70 joules to the cold bath out. D: 100 joules in, 25 joules of work "
            "and 75 joules to the cold bath out.")
def which(c):
    page(c, FULL, H)
    step, w = 3.42, 3.1
    for k, (name, crossed) in enumerate(BOXES.items()):
        x = k * step
        bath(c, x + 0.02, x + w, 5.95, "hot", True)
        bath(c, x + 0.02, x + w, 0.4, "cold", False)
        machine(c, x + 1.35, 3.2, 5.64, 0.71, **crossed, r=0.55, reach=0.95, broad=0.24, words=name)
    assert 3 * step + w < BIG + 0.01
