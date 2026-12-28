"""Q2, Chapter 2, fig:lev-price-error. Mean size of the error against the processor time. Data: data/Q2/methods-15, errors.csv and energies.csv."""
from _q2_02 import COLOUR, FULL, STRUT, computed, figure, frame, level, math, page, table, tens

WHERE = {}


def prices():
    out = {}
    for r in table("methods-15", "energies"):
        out.setdefault((r["method"], r["set"]), []).append(float(r["processor_s"]))
    errors = {}
    for r in table("methods-15", "errors"):
        errors.setdefault((r["method"], r["set"]), []).append(abs(float(r["error_kJ_mol"])))
    return {k: (sum(out[k]), sum(errors[k]) / len(errors[k])) for k in errors}


@figure("q2-02-error-against-price", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="A graph with the processor time for eighteen molecules to the right and the mean size of the error upwards, both on scales with equal steps for equal factors. Nine points. They fall from the upper left to the lower right, but not on one line.")
def price(c):
    page(c, FULL, 3.3)
    data = prices()
    x0, x1 = math.floor(math.log10(min(t for t, _ in data.values()))), math.ceil(math.log10(max(t for t, _ in data.values())))
    f = frame(c, (x0, x1), (0, 2.3), (1.5, 1.15, 13.1, 7.7))
    f.axes("", "", grid=False, xticks=[], xticklabels=[], yticks=[], yticklabels=[])
    for k in range(x0, x1 + 1):
        c.segment(f(k, 0), f(k, 2.3), color="light", width=0.7)
    for v in (1, 2, 5, 10, 20, 50, 100, 200):
        y = f(0, math.log10(v))[1]
        c.segment((1.5, y), (13.1, y), color="light", width=0.7)
        c.text((1.4, y), STRUT + str(v), pos="left", gap=0, size="footnotesize")
    tens(c, "x", x0, x1, lambda k: f(k, 0)[0], 1.15)
    for (m, basis), (t, e) in data.items():
        at = f(math.log10(t), math.log10(e))
        computed(c, at, COLOUR[m], r=2.8)
        c.text(at, STRUT + level(m, basis), pos=WHERE.get((m, basis), "right"), gap=4, color=COLOUR[m], size="small")
    c.text((0.05, 8.0), STRUT + "mean size of the error, kJ/mol", pos="right", gap=0)
    c.text((7.3, 0.25), STRUT + "processor time for eighteen molecules, s")
