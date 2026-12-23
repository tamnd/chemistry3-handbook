"""A2, Chapter 9, fig:exh-strike-out. Three invented pairs of sheets for one formula, before and after a drop of heavy water."""

from _a2_09 import FULL, GREY, STRUT, Sheet, figure, page, printed, tag

SHEETS = {"A": [(11.2, 1, (), 60, None), (2.38, 2, ((7.5, 3),), None, None), (1.16, 3, ((7.5, 2),), None, None)],
          "B": [(3.67, 3, (), None, None), (2.06, 3, (), None, None)],
          "C": [(8.05, 1, (), None, None), (4.23, 2, ((7.1, 3),), None, None), (1.31, 3, ((7.1, 2),), None, None)]}
assert all(sum(r[1] for r in rows) == 6 for rows in SHEETS.values())


@figure("a2-09-problem-acid-or-ester", size=(FULL, 3.6), aspect="auto", kind="spectrum",
        alt="Three columns of two proton spectra from 12.5 to 0 ppm. A: before the drop a wide hill at 11.2 with the area 1, a signal at 2.4 with 2 and one at 1.2 with 3; after "
            "it the hill is gone. B: signals at 3.7 and 2.1 with 3 each, before and after. C: signals at 8.05 with 1, 4.2 with 2 and 1.3 with 3, before and after. After the drop a "
            "grey line stands at 4.8 in all of them.")
def sheets(c):
    page(c, FULL, 3.6)
    for k, (name, rows) in enumerate(SHEETS.items()):
        x0 = 0.2 + 4.47 * k
        tag(c, x0 + 0.35, 8.55, name)
        for j, low in enumerate((5.05, 1.15)):
            s = Sheet(c, (x0, x0 + 4.15, low, low + 3.0), 12.5, 0, "proton", (12, 9, 6, 3, 0) if j else (), "shift in ppm" if j else "", mark=False)
            now = [r for r in rows if not (j and r[0] > 11)]
            printed(c, s, [*now, *([(4.8, 1, (), 12, GREY)] if j else [])], mhz=300, top=0.62, width=9)
            if name == "A" and j == 0:                     # the hill is low, so an arrow shows it
                c.arrow((s.x(11.2), low + 1.3), (s.x(11.2), low + 0.45), color=GREY, width=0.8)
            for at, n, _, w, _ in now:
                up = {3: 0.7, 2: 0.52, 1: 0.44}[n] if not w else 0.5
                shift = {1.16: 0.12, 2.38: -0.12, 2.06: 0.1}.get(at, 0)
                s.name(at, up, str(n), dx=shift, dy=0.1)
            c.text((x0 + 2.3, low + 2.75), STRUT + ("after the drop" if j else "before the drop"), color="mutedtext")
