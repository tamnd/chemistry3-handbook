"""Q2, Chapter 4, fig:min-learn-the-bowl. The guessed valley beside the true one after 1, 3, 5 and 8 steps. The moving twin is interactive/learn-the-bowl."""
from _q2_04 import FULL, HYBRID, FILL, MB, STRUT, figure, lines, math, np, page, rows, tint


def ellipse(xx, xy, yy, height=1.0, n=90):
    """The line on which a bowl with these curvatures has one height: u B u = height."""
    w, v = np.linalg.eigh(np.array([[xx, xy], [xy, yy]]))
    t = np.linspace(0, 2 * math.pi, n)
    return (v @ np.array([np.sqrt(height / w[0]) * np.cos(t), np.sqrt(height / w[1]) * np.sin(t)])).T


@figure("q2-04-learn-the-bowl", size=(FULL, 2.2), kind="graph",
        alt="Four small pictures with a grey ellipse, long and narrow and lying aslant from the lower left to the upper right. A blue ellipse is the guess. After 1 step it stands nearly upright, after 3 steps it leans over, after 5 steps it lies almost on the grey one, and after 8 steps it covers it.")
def chart(c):
    page(c, FULL, 2.2)
    guess = {int(r["step"]): [float(r[k]) for k in ("xx", "xy", "yy")] for r in rows("Q2", "muller-brown", "extract", "guesses.csv")}
    true = MB.surface(-0.5582, 1.4417)[3:]
    lens = np.linalg.eigvalsh(np.array([[true[0], true[1]], [true[1], true[2]]]))
    assert [round(float(v)) for v in lens] in ([410, 4068], [411, 4068])
    k = 1.75 * math.sqrt(410)
    for i, n in enumerate((1, 3, 5, 8)):
        at = np.array([1.8 + 3.3 * i, 3.45])
        c.polygon([tuple(p) for p in at + k * ellipse(*true)], color="muted", fill=tint("#6B7280", 0.65), width=0.9, layer=FILL)
        c.polygon([tuple(p) for p in at + k * ellipse(*guess[n])], color=HYBRID, width=1.8)
        c.point(at, color="ink", r=1.8)
        lines(c, at[0], 0.85, f"after {n} step" + ("s" if n > 1 else ""))
    lines(c, 6.7, 0.3, "grey: the true valley; blue: the valley in the notebook", color="muted")
