"""A2, Chapter 10, fig:crs-photo. Near in the drawing and far along the bonds, and the other way round."""

from _a2_10 import COSY, FULL, GREY, PROTON, STRUT, WRONG, drawn, figure, math, page


@figure("a2-10-error-map-is-a-photo", size=(FULL, 3.0), aspect="auto", kind="structure",
        alt="The skeleton of linalool with four hydrogen atoms drawn. b at the CH2 end and i at the CH3 are near each other, with a grey dotted line marked "
            "near, five bonds, no spot. c at the CH and e at the CH2 beside it are joined by a blue path along three bonds, marked three bonds, a spot.")
def photo(c):
    page(c, FULL, 3.0)
    d = drawn(c, "linalool", 6.2, 4.3, 1.9)
    at = {}
    for n, atom, angle, far in (("b", 11, 0, 1.0), ("i", 8, -90, 0.95), ("c", 4, 90, 0.95), ("e", 5, -90, 0.95)):
        x, y = d.atom(atom)
        k = math.radians(angle)
        q = (x + far * math.cos(k), y + far * math.sin(k))
        at[n] = q
        c.segment((x, y), (x + (far - 0.24) * math.cos(k), y + (far - 0.24) * math.sin(k)), color=PROTON, width=1.0)
        c.circle(q, 0.24, n=48, color=PROTON, fill="white", width=1.2)
        c.text(q, STRUT + n, color=PROTON)
    b, i = at["b"], at["i"]
    c.segment((b[0] + 0.05, b[1] + 0.27), (i[0] - 0.05, i[1] - 0.27), color=GREY, width=1.6, dash="dotted")
    p = [at["c"], d.atom(4), d.atom(5), at["e"]]
    c.segment((p[0][0], p[0][1] - 0.24), p[1], color=COSY, width=3)
    c.segment(p[1], p[2], color=COSY, width=3)
    c.segment(p[2], (p[3][0], p[3][1] + 0.24), color=COSY, width=3)
    c.text((p[1][0] + 0.4, p[0][1]), STRUT + "c and e: three bonds, a spot", pos="right", gap=0, color=COSY)
    c.text((13.35, 1.1), STRUT + "b and i: near on paper,", pos="left", gap=0, color=WRONG)
    c.text((13.35, 0.6), STRUT + "five bonds, no spot", pos="left", gap=0, color=WRONG)
