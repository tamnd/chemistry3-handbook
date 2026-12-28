"""Q2, Chapter 2, fig:lev-chains. The processor time of one energy for the alkanes. Data: data/Q2/chain-times, times.csv."""
from _q2_02 import COLOUR, FULL, STRUT, computed, figure, frame, math, np, page, table, tens

METHODS = ("PBE", "HF", "B3LYP", "MP2", "CCSD(T)")


@figure("q2-02-time-for-growing-chains", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="A graph with the number of functions of the alkanes from methane to hexane to the right and the processor time upwards, both on scales with equal steps for equal factors. Five rising lines. "
            "The line of CCSD(T) is the steepest and ends far above the others.")
def chains(c):
    page(c, FULL, 3.4)
    data = table("chain-times", "times")
    size = {int(r["carbon"]): int(r["functions"]) for r in data}
    times = [math.log10(float(r["total_s"])) for r in data]
    low, high = math.floor(min(times)), math.ceil(max(times))
    f = frame(c, (math.log10(28), math.log10(170)), (low, high), (1.6, 1.75, 9.9, 8.1))
    f.axes("", "", grid=True, xticks=[math.log10(size[n]) for n in range(1, 7)], xticklabels=[str(size[n]) for n in range(1, 7)], yticks=[], yticklabels=[])
    for k in range(low, high + 1):
        c.segment(f(math.log10(28), k), f(math.log10(170), k), color="light", width=0.7)
    tens(c, "y", low, high, lambda k: f(0, k)[1], 1.6)
    for n, word in enumerate(("methane", "ethane", "propane", "butane", "pentane", "hexane"), 1):
        c.text((f(math.log10(size[n]), 0)[0], 0.95 if n % 2 else 0.6), STRUT + word, size="small", color="muted")
    for m in METHODS:
        x, y = zip(*[(math.log10(int(r["functions"])), math.log10(float(r["total_s"]))) for r in data if r["method"] == m], strict=True)
        c.path([f(a, b) for a, b in zip(x, y, strict=True)], color=COLOUR[m], width=1.2)
        for a, b in zip(x, y, strict=True):
            computed(c, f(a, b), COLOUR[m], r=2.4)
        p = np.polyfit(x[-3:], y[-3:], 1)[0]
        c.text((10.1, f(0, y[-1])[1]), STRUT + f"{m}, power {p:.1f}", pos="right", gap=0, color=COLOUR[m])
    c.text((0.05, 8.4), STRUT + "processor time, s", pos="right", gap=0)
    c.text((5.8, 0.2), STRUT + "number of functions")
