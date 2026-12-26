"""O3, Chapter 4, fig:sup-check-mixed. Four sums; two of them take their numbers from two tables."""

from _o3_04 import GREY, page, pka, tint, words

from chb.figlib import FULL, figure

H = 2.2
SUMS = (("A", "phenol with acetate, in DMSO", pka("acetic acid", "dmso"), pka("phenol", "dmso")),
        ("B", "phenol with methoxide, in DMSO", pka("methanol", "dmso"), pka("phenol")),
        ("C", "acetic acid with phenoxide, in water", pka("phenol"), pka("acetic acid")),
        ("D", "benzenethiol with acetate, in DMSO", pka("acetic acid"), pka("benzenethiol", "dmso")))


@figure("o3-04-check-mixed-tables", size=(FULL, H), kind="graph",
        alt="Four notes. A: phenol with acetate in DMSO, lg K = 12.6 - 18.0. B: phenol with methoxide in DMSO, lg K = 29.0 - 10.0. C: acetic acid with phenoxide in water, "
            "lg K = 10.0 - 4.8. D: benzenethiol with acetate in DMSO, lg K = 4.8 - 10.3.")
def notes(c):
    page(c, FULL, H)
    for k, (letter, text, base, acid) in enumerate(SUMS):
        x, y = 0.15 + 6.68 * (k % 2), 3.45 - 2.3 * (k // 2)
        c.rounded_rect(x, y, x + 6.48, y + 2.0, 0.12, color=GREY, width=0.8, fill=tint(GREY, 0.95))
        c.circle((x + 0.42, y + 1.5), 0.25, fill="white", color="ink", width=0.9)
        words(c, x + 0.42, y + 1.5, letter)
        words(c, x + 0.82, y + 1.5, text, pos="right")
        words(c, x + 3.24, y + 0.6, f"$\\lg K = {base:.1f} - {acid:.1f} = {'+' if base > acid else ''}{round(base, 1) - round(acid, 1):.1f}$")
    words(c, 6.73, 0.5, "in each sum: first the number of the base, then the number of the acid", "mutedtext")
