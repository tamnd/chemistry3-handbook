"""Q2, Chapter 5, fig:sad-check-motion. For the check: three motions of flat ammonia, seen from above and from the side."""
from _q2_05 import BAD, FULL, STRUT, arrow_rows, atoms, ball, card, figure, motion, np, page, umbrella


@figure("q2-05-check-which-motion", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="Three cards. In A the flat molecule is seen from above, and all three hydrogen atoms move away from the nitrogen atom. In B it is seen from the side, the nitrogen atom moves up and the hydrogen atoms move down. In C it is seen from above again, and the hydrogen atoms move sideways, so that the angles between them change.")
def chart(c):
    page(c, FULL, 1.95)
    sym, xyz = atoms("ammonia-turn", "ammonia-flat")
    shift = xyz - xyz[0]
    for i, (name, wave) in enumerate((("A", 4), ("B", 1), ("C", 2))):
        x = 2.35 + 4.45 * i
        card(c, x - 2.1, 0.25, x + 2.1, 4.8)
        c.text((x - 1.8, 4.4), STRUT + rf"\textbf{{{name}}}", pos="right", gap=0)
        c.text((x + 1.85, 4.4), STRUT + ("from the side" if wave == 1 else "from above"), pos="left", gap=0, size="footnotesize", color="muted")
        if wave == 1:
            umbrella(c, (x, 2.2), h=0.01, scale=0.0135, bond=100, rn=0.36, rh=0.27, arrows=1.2, spin=20)
            continue
        v = np.array(arrow_rows("ammonia-flat", wave))
        if v[1] @ shift[1] < 0:
            v = -v
        at = np.array([x - 0.3, 2.2])
        spots = [at + 0.0115 * q[:2] for q in shift]
        for q in spots[1:]:
            c.segment(spots[0], q, color="#475569", width=3.0)
        for s, q in zip(sym, spots, strict=True):
            ball(c, q, s, 0.36 if s == "N" else 0.27)
        assert wave != 4 or abs(v[1] @ shift[1] - np.linalg.norm(shift[1])) < 0.5     # all three N-H bonds grow together
        motion(c, spots, v[:, :2], 0.62, color=BAD, r=[0.4, 0.3, 0.3, 0.3])
