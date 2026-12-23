"""S13, Chapter 7, fig:roo-problem-who-am-i. Five envelopes with an address and no name."""

from _s13 import page

from chb.figlib import FULL, boxes, figure, tint

ADDRESS = (("A", "[Ne] 3s2 3p5", "Cl"), ("B", "[Ar] 4s1", "K"), ("C", "[Ar] 3d5 4s2", "Mn"), ("D", "[He] 2s2", "Be"), ("E", "[Ar] 3d10 4s2 4p6", "Kr"))
assert all(boxes.electrons(text) == boxes.electrons_of(s) for _, text, s in ADDRESS)


def signs(text):
    core, config = boxes.read(text)
    return rf"[\mathrm{{{core}}}]\," + r"\,".join(rf"{s[0]}\mathrm{{{s[1]}}}^{{{n}}}" for s, n in config.items())


@figure("s13-07-problem-who-am-i", size=(FULL, 1.75), kind="drawing",
        alt="Five envelopes. A: neon in brackets, 3s2 3p5. B: argon in brackets, 4s1. C: argon in brackets, 3d5 4s2. D: helium in brackets, 2s2. "
            "E: argon in brackets, 3d10 4s2 4p6. Under each address stands an empty line for the name.")
def envelopes(c):
    page(c, FULL, 1.75)
    w, h = 3.95, 1.95
    for k, (name, text, _) in enumerate(ADDRESS):
        x, y = (0.25 + 4.5 * k, 2.3) if k < 3 else (2.5 + 4.5 * (k - 3), 0.12)
        c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color="ink", width=0.9, fill="#FBF7EC", layer=0)
        c.path([(x + w - 0.62, y + h - 0.7), (x + w - 0.15, y + h - 0.7), (x + w - 0.15, y + h - 0.15), (x + w - 0.62, y + h - 0.15)], closed=True,
               color="#0F6868", width=0.9, dash="dashed", fill=tint("#0F6868", 0.8), layer=1)
        c.text((x + w - 0.385, y + h - 0.425), rf"\textbf{{{name}}}", pos="center")
        c.label((x + 0.25, y + 1.05), signs(text), pos="right", gap=0)
        c.segment((x + 0.25, y + 0.35), (x + 2.6, y + 0.35), color="muted", width=0.7)
