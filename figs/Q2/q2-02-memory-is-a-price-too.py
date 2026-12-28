"""Q2, Chapter 2, fig:lev-memory. Bytes to keep against the number of functions, from the counts of the section."""
from _q2_02 import FORCE, FULL, HF, HYBRID, INK, STRUT, WAVE, figure, frame, lines, math, page, tens


def store(what, k):
    """Bytes, eight for each number."""
    o, v = k / 10, 9 * k / 10
    return 8 * {"cloud": k * k, "fitted": 3 * k * k * k / 2, "all": k ** 4 / 8, "double": o * o * v * v}[what]


@figure("q2-02-memory-is-a-price-too", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A graph with the number of functions from 10 to 10 000 to the right and the memory upwards, from a kilobyte to a petabyte, both on scales with steps of ten. Four straight lines: the cloud with slope 2, the fitted pushes "
            "with slope 3, the double lifts and all pushes with slope 4. Two dashed lines mark 16 gigabytes and 1 terabyte. All pushes pass 16 gigabytes near 360 functions.")
def memory(c):
    page(c, FULL, 3.1)
    assert abs(store("all", 115) / 1e9 - 0.175) < 0.001 and abs((16e9) ** 0.25 - 355.7) < 0.1
    f = frame(c, (1, 4), (3, 15), (2.0, 1.15, 10.2, 7.0))
    f.axes("", "", grid=True, xticks=[1, 2, 3, 4], yticks=[3, 6, 9, 12, 15], xticklabels=[""] * 4, yticklabels=[""] * 5)
    tens(c, "x", 1, 4, lambda k: f(k, 3)[0], f(1, 3)[1], labels={1: "10", 2: "100", 3: "1000", 4: "10 000"})
    tens(c, "y", 3, 15, lambda k: f(1, k)[1], f(1, 3)[0], labels={3: "1 kB", 6: "1 MB", 9: "1 GB", 12: "1 TB", 15: "1000 TB"})
    c.text((0.1, 7.45), STRUT + "memory", pos="right", gap=0)
    c.text((6.1, 0.3), STRUT + "number of functions")
    for y, w in ((math.log10(16e9), "16 GB, a usual laptop"), (12, "1 TB")):
        c.segment(f(1, y), f(4, y), color=INK, width=1.0, dash="dashed")
        c.text((f(1, y)[0] + 0.15, f(1, y)[1] + 0.25), STRUT + w, pos="right", gap=0, size="small")
    for what, colour, words, dy in (("cloud", HF, ("the cloud",), 0), ("fitted", FORCE, ("fitted pushes",), -0.05), ("double", WAVE, ("double lifts",), -0.05), ("all", HYBRID, ("all pushes",), 0.1)):
        a, b = math.log10(store(what, 10)), math.log10(store(what, 1e4))
        x0 = 1 if a >= 3 else 1 + (3 - a) / ((b - a) / 3)
        x1 = 4 if b <= 15 else 4 - (b - 15) / ((b - a) / 3)
        c.segment(f(x0, max(a, 3)), f(x1, min(b, 15)), color=colour, width=1.6)
        if what == "all":
            lines(c, *f(3.35, 13.9), *words, pos="left", color=colour)
        else:
            lines(c, 10.35, f(4, min(b, 15))[1] + dy, *words, pos="right", color=colour)
