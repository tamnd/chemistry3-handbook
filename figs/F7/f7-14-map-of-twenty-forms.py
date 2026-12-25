"""F7, Chapter 14, fig:flx-map. The twenty forms and the thirty steps, from the data folder F7/berry-map."""

from _f7_14 import FAR, FORMS, STEPS, name, page, polar

from chb.figlib import FULL, figure

NEXT = {f: {STEPS[f, k] for k in range(1, 6) if (f, k) in STEPS} for f in FORMS}


def rings():
    """An outer ring of ten forms that begins at 12+, whose inner partners are joined at every third one."""
    def walk(way):
        if len(way) == 10:
            if way[0] not in NEXT[way[-1]]:
                return None
            inner = [next(iter(NEXT[f] - {way[k - 1], way[(k + 1) % 10]})) for k, f in enumerate(way)]
            good = len(set(inner) | set(way)) == 20 and all(inner[(k + 3) % 10] in NEXT[inner[k]] for k in range(10))
            return (way, inner) if good and way[5] == "12-" else None
        for f in sorted(NEXT[way[-1]] - set(way)):
            got = walk([*way, f])
            if got:
                return got
        return None
    return walk(["12+"])


@figure("f7-14-map-of-twenty-forms", size=(FULL, 3.6), kind="drawing",
        alt="Twenty small fields in two rings of ten, with 30 lines between them. Each field has the name of a form, a pair of numbers with a plus or a minus. Three lines leave each field. The fields 12 plus and 12 minus are marked and lie on opposite sides of the outer ring.")
def web(c):
    page(c, FULL, 3.6)
    outer, inner = rings()
    at = {}
    for k in range(10):
        a = 180 - 36 * k
        for f, rx, ry in ((outer[k], 5.6, 4.1), (inner[k], 3.1, 2.35)):
            x, y = polar(1, a)
            at[f] = (6.73 + rx * x, 4.57 + ry * y)
    lines = {tuple(sorted((f, g))) for f in FORMS for g in NEXT[f]}
    assert len(lines) == 30 and len(at) == 20 and FAR["12-"] == 5
    for f, g in sorted(lines):
        c.segment(at[f], at[g], color="muted", width=1.1)
    for f, (x, y) in at.items():
        main = f[:2] == "12"
        c.rounded_rect(x - 0.52, y - 0.27, x + 0.52, y + 0.27, 0.12, color="ink", width=2.0 if main else 0.8, fill="#F6C98A" if main else "#E8EEF7" if f[2] == "+" else "white")
        c.text((x, y), name(f), size="small")
