"""Q2, Chapter 5, fig:sad-arrows. The motion that belongs to the imaginary wave of flat ammonia, and the whole list."""
from _q2_05 import BAD, FULL, MEASURED, PASS, STRUT, ammonia, card, figure, lines, np, num, page, tint, umbrella, waves_of


@figure("q2-05-arrows-of-the-one-wave", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Left, flat ammonia seen a little from above, with a short red arrow up at the nitrogen atom and three longer red arrows down at the hydrogen atoms. Right, a list of six wavenumbers. The first one carries the letter i and is marked, and the other five have no mark.")
def chart(c):
    page(c, FULL, 2.6)
    w = waves_of(ammonia, "place", "ammonia-flat")
    assert len(w) == 6 and w[0] < 0 < w[1]
    a = [[float(r[k]) for k in "xyz"] for r in ammonia("arrows") if r["place"] == "ammonia-flat" and r["wave"] == "1"]
    ratio = abs(a[0][2] / a[1][2])
    assert abs(ratio - 3 * 1.00782503 / 14.003074) < 2e-3 and np.abs(np.array(a)[:, :2]).max() < 1e-3
    umbrella(c, (3.7, 3.95), h=0.01, scale=0.021, bond=100, tilt=20, rn=0.46, rh=0.34, arrows=1.15, spin=20)
    lines(c, 3.7, 1.35, "While each hydrogen atom goes 1,", f"the nitrogen atom goes {num(ratio, 2)}, the other way.", "The middle of the mass stays.", color="muted")
    c.segment((7.6, 0.5), (7.6, 6.1), color="light", width=0.6)
    c.text((10.3, 5.95), STRUT + "the six waves, cm⁻¹", color="muted")
    same = [w[0], w[1], w[3], w[4]]
    assert abs(w[1] - w[2]) < 1.5 and abs(w[4] - w[5]) < 1.5
    words = ("the umbrella turns over", "two bends in the plane", "all three N-H together", "two more N-H stretches")
    y = 5.15
    for i, (v, s) in enumerate(zip(same, words, strict=True)):
        if i == 0:
            card(c, 7.8, y - 0.42, 13.0, y + 0.42, color=PASS, fill=tint(PASS, 0.9), width=1.1)
        n = f"{abs(v):.0f}" + ("i" if v < 0 else "") + (", twice" if i in (1, 3) else "")
        c.text((8.0, y + 0.02), STRUT + n, pos="right", gap=0, color=PASS if i == 0 else MEASURED)
        c.text((8.0, y - 0.42) if i else (9.3, y + 0.02), STRUT + s, pos="right", gap=0, size="footnotesize", color=BAD if i == 0 else "muted")
        y -= 0.95 if i == 0 else 1.15
