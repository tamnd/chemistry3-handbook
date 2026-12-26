"""O3, Chapter 3: one total two splits."""

from _o3_03 import table
from _o3_03_draw import FULL, page, EMPTY_INK, FULL_INK, tint, words, figure


@figure("o3-03-one-total-two-splits", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Two frames with bars for the four parts of the hill of ethane in kilojoules per mole. Left, only turned: motion "
            "plus 38.9, pull minus 95.8, push between the electrons plus 53.5, push between the nuclei plus 16.6, sum 13.3. "
            "Right, with the best shape on top: minus 12.3, plus 870.9, minus 401.9, minus 444.0, sum 12.7.")
def one_total_two_splits(c):
    page(c, FULL, 2.9)
    E1 = 2625.4996
    rows = {(r["turn_deg"], r["shape_of"]): [float(r[k]) for k in ("motion_hartree", "pull_hartree", "electrons_push_hartree", "nuclei_push_hartree", "total_hartree")] for r in table("corners") if r["method"] == "HF"}
    names = ["motion", "pull", "electrons push", "nuclei push", "sum"]
    for x, shape, title, unit in ((5.0, "60", "only turned", 100), (11.3, "0", "with its best shape", 900)):
        s = 1.75 / unit
        words(c, x, 6.95, title)
        c.segment((x, 0.75), (x, 6.6), color="ink", width=0.7)
        for k, (a, b) in enumerate(zip(rows["60", "60"], rows["0", shape])):
            v, y = E1 * (b - a), 5.65 - 1.17 * k
            ink = "#1F2937" if k == 4 else (FULL_INK if v < 0 else EMPTY_INK)
            c.polygon([(x, y), (x + s * v, y), (x + s * v, y + 0.62), (x, y + 0.62)], fill=tint(ink, 0.5), color=ink, width=0.8)
            words(c, x + s * v + (0.12 if v > 0 else -0.12), y + 0.31, (f"+{v:.1f}" if v > 0 else f"$-${-v:.1f}"), ink, pos="right" if v > 0 else "left")
            if shape == "60":
                words(c, 0.15, y + 0.31, names[k], pos="right")
    words(c, 6.8, 0.3, "on top minus gap form, kJ/mol; the right scale is nine times as coarse", "mutedtext")
