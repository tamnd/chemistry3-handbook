"""O1, Chapter 12, fig:rad-wheel. The two turning steps of chlorine and methane as a wheel, and each step with its hooks."""

from _o1_12 import CL, arc, page, state, step, tint, words

from chb.figlib import FULL, figure

H = 3.1
P, R = (3.75, 3.95), 1.5


@figure("o1-12-chain-as-a-wheel", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Left, a wheel with two radicals on its rim: a chlorine atom on top and a methyl radical below. On the way down methane goes in and "
            "hydrogen chloride comes out. On the way up chlorine goes in and chloromethane comes out. Right, the two steps with three hooks "
            "each: in step 1 a chlorine atom takes a hydrogen atom of methane, in step 2 the methyl radical takes a chlorine atom of a chlorine "
            "molecule.")
def chain_as_a_wheel(c):
    page(c, FULL, H)
    arc(c, P, R, 66, -62, "accent", 2.0)
    arc(c, P, R, -114, -242, "accent", 2.0)
    c.rounded_rect(P[0] - 0.62, P[1] + R - 0.36, P[0] + 0.62, P[1] + R + 0.36, 0.12, fill=tint(CL, 0.78), color=CL, width=0.9)
    c.label((P[0], P[1] + R), r"\mathrm{Cl}\,{\bullet}", pos="center")
    c.rounded_rect(P[0] - 0.72, P[1] - R - 0.36, P[0] + 0.72, P[1] - R + 0.36, 0.12, fill=tint("#1D4ED8", 0.82), color="#1D4ED8", width=0.9)
    c.label((P[0], P[1] - R), r"\mathrm{CH_3}\,{\bullet}", pos="center")
    words(c, P[0], P[1] + 0.22, "one turn")
    words(c, P[0], P[1] - 0.25, "one radical")
    # in and out: right side is step 1, left side is step 2
    for s, into, out in ((1, "CH_4", "HCl"), (-1, "Cl_2", "CH_3Cl")):
        x = P[0] + s * R
        up, down = (into, out) if s == 1 else (out, into)
        for k, (what, comes) in enumerate(((up, up == into), (down, down == into))):
            y = P[1] + (0.75 if k == 0 else -0.75)
            a, b = (x + s * 1.0, y), (x + s * 0.12, P[1] + (0.42 if k == 0 else -0.42))
            c.path([a, b] if comes else [b, a], color="muted", width=0.9, arrow="->")
            c.label((x + s * 1.05, y), r"\mathrm{%s}" % what, pos="right" if s == 1 else "left")
    for name, y, t in (("chlorine-atom-and-methane", 5.55, "step 1"), ("methyl-radical-and-chlorine", 2.45, "step 2")):
        m = step(name)
        d, _ = state(c, m, 1, 8.0, y, bond=1.1, letters="all")
        words(c, 8.0, y + 1.15, t, "accent", pos="right")
        x = 8.0
        c.path([(x, y - 1.15), (x + 0.7, y - 1.15)], color="ink", width=0.8, arrow="->")
        state(c, m, 2, x + 1.0, y - 1.15, bond=1.1, letters="all")
