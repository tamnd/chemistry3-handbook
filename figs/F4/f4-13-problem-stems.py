"""F4, Chapter 13, fig:wor-problem-stems. Eight public names of medicines for exr:wor-eight-medicines, without their stems marked."""

from _f4_world import MARK, STEMS, STRUT, page, tint

from chb.figlib import FULL, figure

NAMES = ("metoprolol", "oseltamivir", "ampicillin", "valsartan", "lidocaine", "atorvastatin", "enalapril", "pantoprazole")
assert sorted(s for s, _, _ in STEMS) == sorted(s for n in NAMES for s, _, _ in STEMS if n.endswith(s))


@figure("f4-13-problem-stems", size=(FULL, 1.05), aspect="auto", kind="drawing",
        alt="Eight cards with the names metoprolol, oseltamivir, ampicillin, valsartan, lidocaine, atorvastatin, enalapril and "
            "pantoprazole. Under each name is an empty line for its family.")
def problem_stems(c):
    page(c, FULL, 1.05)
    w, h = 3.2, 1.18
    for i, name in enumerate(NAMES):
        x, y = 0.1 + (w + 0.15) * (i % 4), 1.4 - 1.3 * (i // 4)
        c.rounded_rect(x, y, x + w, y + h, 0.1, width=0.9, fill=tint(MARK, 0.93), color=MARK)
        c.text((x + w / 2, y + 0.8), STRUT + name)
        c.segment((x + 0.4, y + 0.28), (x + w - 0.4, y + 0.28), color="muted", width=0.7, dash="dashed")
