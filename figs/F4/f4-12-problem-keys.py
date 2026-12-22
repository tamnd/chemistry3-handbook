"""F4, Chapter 12, fig:smi-problem-keys. Six pairs of InChIKeys, cut into their three parts."""

from _f4_12 import COUNT, MARK, PLUS, mono, page, tint

from chb.figlib import FULL, figure

# carvone twice, caffeine and theobromine, benzoic acid and its ion, cinnamaldehyde twice, aspirin twice, limonene twice (PubChem)
PAIRS = (
    ("ULDHMXUKGWMISQ-SECBINFHSA-N", "ULDHMXUKGWMISQ-VIFPVBQESA-N"),
    ("RYYVLZVUVIJVGH-UHFFFAOYSA-N", "YAPQBXQYLJRXSA-UHFFFAOYSA-N"),
    ("WPYMKLBDIGXBTP-UHFFFAOYSA-N", "WPYMKLBDIGXBTP-UHFFFAOYSA-M"),
    ("KJPRLNWUNMBNBZ-QPJJXVBHSA-N", "KJPRLNWUNMBNBZ-DAXSKMNVSA-N"),
    ("BSYNRYMUTXBXSQ-UHFFFAOYSA-N", "BSYNRYMUTXBXSQ-UHFFFAOYSA-N"),
    ("XMGQYMWWDOXHJM-UHFFFAOYSA-N", "XMGQYMWWDOXHJM-JTQLQIEISA-N"),
)


@figure("f4-12-problem-keys", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Six numbered pairs of keys, each cut into 14, 10 and 1 letters. " + " ".join(f"Pair {n}: {a} and {b}." for n, (a, b) in enumerate(PAIRS, 1)))
def keys(c):
    page(c, FULL, 2.2)
    for n, pair in enumerate(PAIRS, 1):
        x0, y0 = 0.1 + 6.75 * ((n - 1) % 2), 4.75 - 1.85 * ((n - 1) // 2)
        c.text((x0 + 0.2, y0), rf"\strut {n}", color=MARK)
        for row, key in enumerate(pair):
            x, y = x0 + 0.5, y0 + 0.36 - 0.72 * row
            for part, w, col in zip(key.split("-"), (3.05, 2.25, 0.5), (MARK, PLUS, COUNT), strict=True):
                c.rounded_rect(x, y - 0.3, x + w, y + 0.3, 0.06, fill=tint(col, 0.88), color=None)
                c.text((x + w / 2, y), r"\strut " + mono(part), size="small")
                x += w + 0.1
