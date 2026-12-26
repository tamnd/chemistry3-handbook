"""O3, Chapter 14: valley or pass."""

from _o3_14 import HELPS, middle
from _o3_14_draw import FULL, page, axes, curve, LINES, model, MODELS, np, tag, words, figure


@figure("o3-14-valley-or-pass", size=(FULL, 2.9), aspect="auto", kind="energy-profile",
        alt="Two graphs of the energy against the place of C6. In model A there are two valleys, near C1 and near C2, with a "
            "pass in the middle. In model B there is one valley, and it lies in the middle.")
def valley_or_pass(c):
    page(c, FULL, 2.9)
    u = np.linspace(-1.75, 1.75, 141)
    for k, (m, help_, say) in enumerate((("A", 40.0, "the bridge is a pass"), ("B", HELPS[3], "the bridge is a valley"))):
        at = axes(c, (0.9 + 6.9 * k, 6.1 + 6.9 * k, 1.35, 6.2), (-1.75, 1.75), (0, 70), [-1, 0, 1], [], "", "energy" if k == 0 else "", xwords=["at C1", "middle", "at C2"])
        e = middle(u, help_)
        e = e - e.min() + 9
        curve(c, at, u, e, (0, 58), MODELS[m], 1.9, LINES[m])
        q = at(0, float(e[70]))
        c.circle(q, 0.11, fill=MODELS[m], color=MODELS[m], width=0.5, layer=6)
        words(c, q[0], q[1] + 0.42 if m == "A" else at(0, 48)[1], say, MODELS[m])
        tag(c, m, 1.4 + 6.9 * k, 5.75)
    words(c, 6.7, 0.35, "where C6 stands")
    model(c, 13.3, 0.35)
