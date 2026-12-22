"""F2, Chapter 3, fig:eha-hood-is-not-a-shield. What the sash stops: a splash that would meet the face. It does nothing when it is up or when the head is inside."""

from _f2_03 import flask, hood, person, vapour, way

from chb.figlib import FULL, figure


@figure("f2-03-hood-is-not-a-shield", size=(FULL, 2.2), kind="drawing",
        alt="Three hoods from the side, with a person and a flask. (a) The sash is low, and the way of a splash from the flask to the face ends at the glass. "
            "(b) The sash is up, and the way ends at the face. (c) The head is inside the hood, over the flask, and dots of vapour are round the face.")
def glass(c):
    c.view(0, 13.4, 0, 5.56)
    s = 0.78
    for i in range(3):
        at = (1.9 + 4.5 * i, 0.55)
        hood(c, at, s, sash=1.7 if i == 0 else 2.75, duct=0.35)
        work = (at[0] + 1.6 * s, at[1])
        flask(c, work, 0.7 * s, 0.85 * s)
        neck = (work[0], work[1] + 0.95 * s)
        if i < 2:
            face = (at[0] - 0.52 * s, at[1] + 2.42 * s)
            person(c, (at[0] - 1.05 * s, at[1] + 1.6 * s), s, reach=(1.75, -0.85))
            hit = (at[0] + 0.17 * s, neck[1] + (face[1] - neck[1]) * (neck[0] - at[0] - 0.17 * s) / (neck[0] - face[0]))
            way(c, [neck, hit if i == 0 else face], blocked=i == 0)
        else:
            person(c, (at[0] - 0.25 * s, at[1] + 1.3 * s), s, reach=(1.45, -0.75), lean=0.9)
            vapour(c, neck, [(0, 0.0), (-0.1, 0.18), (0.12, 0.3), (-0.12, 0.5), (0.05, 0.7), (-0.15, 0.95), (0.2, 0.95), (-0.35, 0.3), (0.3, 0.55), (0.0, 1.25)])
        c.text((at[0] - 1.75, 5.2), f"({'abc'[i]})", pos="right", gap=0)
