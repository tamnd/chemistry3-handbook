"""Q2, Chapter 5, fig:sad-chair-to-twist. Chair, half-chair and twist, with the motion of the imaginary wave of the half-chair."""
from _q2_05 import BAD, FULL, RING, STRUT, atoms, figure, laid_on, lines, np, num, page, pucker, ring, ring_draw, ring_heights, ring_place


@figure("q2-05-ring-chair-to-twist", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="Three rings of six carbon atoms side by side. Left the chair, in the middle the half-chair with four neighbours nearly in one plane and red arrows at its atoms, right the twist. Under each ring stands its height over the chair.")
def chart(c):
    page(c, FULL, 2.2)
    _, mid = atoms("ring-flip", "half-chair")
    ends = [atoms("ring-flip", f"way-end-{n}")[1] for n in ("one", "two")]
    chair, twist = sorted(ends, key=lambda q: abs(pucker(q)[1] - 90), reverse=True)
    assert min(pucker(chair)[1], 180 - pucker(chair)[1]) < 12 and abs(pucker(twist)[1] - 90) < 12
    v = np.array([[float(r[k]) for k in "xyz"] for r in ring("arrows") if r["shape"] == "half-chair" and r["wave"] == "1"])
    e = ring_heights()
    _, axes = ring_place(mid)
    for x, name, q in ((2.4, "chair", chair), (6.73, "half-chair", mid), (11.05, "twist", twist)):
        q = laid_on(q, mid)[0]
        ring_draw(c, (x, 3.1), q, scale=0.0086, turn=TURN, tilt=20, axes=axes, color=RING[name], arrows=v if name == "half-chair" else None, k=0.9, rh=0.085)
        lines(c, x, 0.95, name, f"{num(e[name], 1)} kJ/mol", color=RING[name])
    for x in (4.15, 8.45):
        c.arrow((x, 0.75), (x + 0.75, 0.75), color="ink", width=1.4)
    c.text((6.73, 5.25), STRUT + "one wave with an i: the pass", color=BAD, gap=0)


TURN = 20.0
