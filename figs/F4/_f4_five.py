"""Shared by the figures of F4, Chapter 9, exr:grp-circle-five: five molecules without and with their groups."""

from _f4_groups import GREY, KINDS, glow, groups, has, skeleton
from _f4_tags import STRUT

from chb.figlib import molecules
from chb.figlib.tikz import text_size

FIVE = (
    (has(molecules.structure("structures/capsaicin.yaml"), "amide", "alcohol", "ether", "double"), (3.9, 6.6), "capsaicin"),
    (has(molecules.structure("structures/aspartame.yaml"), "acid", "ester", "amide", "amine"), (10.4, 6.65), "aspartame"),
    (has(molecules.structure("structures/vanillin.yaml"), "aldehyde", "alcohol", "ether"), (2.3, 2.5), "vanillin"),
    (has(molecules.structure("structures/eugenol.yaml"), "alcohol", "ether", "double"), (6.7, 2.5), "eugenol"),
    (has(molecules.structure("structures/geranial.yaml"), "aldehyde", "double", "double"), (11.2, 2.5), "geranial"),
)


def five(c, answer):
    """The five drawings. With the answer each group has its band, and its word stands under the name."""
    for k, (mol, (x, y), name) in enumerate(FIVE):
        d = skeleton(c, mol, (x, y), 0.61)
        low = 4.35 if k < 2 else 0.8
        c.text((x, low), STRUT + rf"\textbf{{{'abcde'[k]}}}\ \ {name}")
        if not answer:
            continue
        kinds = []
        for kind, atoms in groups(mol):
            glow(c, d, atoms, KINDS[kind].colour, 0.2, 0.86 if kind == "double" else 0.7)
            kinds.append(kind)
        kinds = [(kind, kinds.count(kind)) for kind in dict.fromkeys(kinds)]
        words = [("two " if n > 1 else "") + ("OH" if kind == "alcohol" else KINDS[kind].name) + ("s" if n > 1 else "") for kind, n in kinds]
        parts = [rf"\textcolor[HTML]{{{KINDS[kind].colour[1:]}}}{{{t}}}" for (kind, _), t in zip(kinds, words, strict=True)]
        plain = ", ".join(words)
        c.text((x, low - 0.42), STRUT + ", ".join(parts), size="footnotesize", box=text_size(plain, "footnotesize"))


__all__ = ["FIVE", "GREY", "five"]
