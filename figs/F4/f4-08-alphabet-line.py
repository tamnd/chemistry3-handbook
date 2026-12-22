"""F4, Chapter 8, fig:chn-alphabet-line. Where the names of branches stand in the alphabet, and what does not count."""

from _f4_chain import SIDE, letter, page, tint

from chb.figlib import FULL, figure

PINS = (("butyl", 0), ("tert-butyl", 1), ("ethyl", 0), ("methyl", 0), ("propyl", 0), ("propan-2-yl", 1))
assert sorted({letter(n)[0] for n, _ in PINS}) == ["b", "e", "m", "p"]
assert sorted((n for n, _ in PINS), key=letter) == ["butyl", "tert-butyl", "ethyl", "methyl", "propan-2-yl", "propyl"]


@figure("f4-08-alphabet-line", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="The letters a to z in a row. The letters b, e, m and p are marked. Above b stand butyl and tert-butyl, above e ethyl, above m "
            "methyl, and above p propyl and propan-2-yl. Below the row, the parts di, tri, tetra and tert are crossed out: they do not count.")
def alphabet_line(c):
    page(c, FULL, 1.95)
    at = {ch: 0.55 + 0.493 * k for k, ch in enumerate("abcdefghijklmnopqrstuvwxyz")}
    live = {letter(n)[0] for n, _ in PINS}
    for ch, x in at.items():
        if ch in live:
            c.circle((x, 2.0), 0.27, n=40, fill=tint(SIDE, 0.82), color=SIDE, width=0.9)
        c.text((x, 2.0), rf"\strut \textbf{{{ch}}}" if ch in live else rf"\strut {ch}", color=SIDE if ch in live else "mutedtext")
    for name, up in PINS:
        x = at[letter(name)[0]]
        if up == 0:
            c.segment((x, 2.32), (x, 2.85), color=SIDE, width=0.8)
        show = name.replace("tert", r"\textit{tert}")
        c.text((x, 3.12 + 0.55 * up), rf"\strut {show}", color=SIDE)
    c.text((0.35, 0.6), r"\strut not counted:", pos="right", gap=0, color="mutedtext")
    for k, words in enumerate(("di", "tri", "tetra", r"\textit{tert}")):
        x = 4.0 + 1.6 * k
        c.text((x, 0.6), rf"\strut {words}-", color="mutedtext")
        c.segment((x - 0.5, 0.5), (x + 0.5, 0.74), color="#BE123C", width=1.1)
