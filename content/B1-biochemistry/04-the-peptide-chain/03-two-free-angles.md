---
title: Two free angles
---

One bond in three does not turn. That sounds like bad news for a chain that has to fold. In fact it makes the chain simple, and you can see why with a pack of playing cards.

## Cards on a string {#sec:pep-cards}

Each link is a stiff card. Its two α carbons sit at two opposite corners, 3.8 Å apart. The next card begins at the corner where the last one ended. So a chain is a row of cards that hang together at their corners (@fig:pep-cards), and at each corner sits an α carbon with its side chain and its H.

::: figure fig:pep-cards {fig=b1-04-stiff-cards-chain width=1}
A chain as a row of stiff cards. Each card is one link with six atoms. At each corner is an α carbon, and at it two bonds can turn, one into the card before and one into the card after.
:::

At a corner two bonds can turn, and no more. One goes from N to the α carbon and lies in the card before. The other goes from the α carbon to C and lies in the card after. Tell me the two angles at each corner, and I can build the whole backbone.

::: definition def:pep-backbone-angles (The angles φ and ψ) {lean="none: a definition"}
For one residue, *φ* is the dihedral angle of the four atoms C (of the residue before), N, α carbon, C. It belongs to the bond N to α carbon. *ψ* is the dihedral angle of N, α carbon, C, N (of the residue after). It belongs to the bond α carbon to C. Both go from $-180°$ to $+180°$, with the sign of @def:vec-dihedral: look along the middle bond, and clockwise is plus.
:::

A chain of 76 residues has 227 bonds in its backbone, and still you need only about 150 angles for its shape. The third kind of bond is always near 180°.

What happens with $\varphi = \psi = 180°$ everywhere? Then the chain is stretched as far as it can be. Each residue adds about 3.6 Å. This is a little less than the 3.8 Å of a card, because the cards make a zigzag.

::: example ex:pep-stretch (From end to end)
In the crystal the first and the last α carbon of ubiquitin are 37 Å apart. How long would the chain be if somebody pulled it straight?

*Solution.* From the first α carbon to the last one there are 75 steps of 3.64 Å. That is $75 \times 3.64 = 273$ Å, about 27 nm.

*Check.* The path along the cards, corner to corner, is $75 \times 3.81 = 286$ Å. The straight line must be a little shorter than that, and it is. The folded protein is seven times shorter than its stretched chain. A chain does not sit in a cell like a rod. Something holds it together, and you will see the first part of the answer in the next section.
:::

## Most pairs do not fit {#sec:pep-bumps}

Two free angles, each with 360°: is each pair possible? Try it (@fig:pep-turn). Take a residue in the middle of a chain and turn φ and ψ in steps. At most settings an O runs into another O, or an H into a carbon. Two atoms without a bond cannot come as close as they like. For each pair of elements there is a distance at which they push each other away.

::: figure fig:pep-turn {fig=b1-04-turn-phi-psi interactive=turn-phi-psi width=0.97}
An alanine between two links. Step through the two angles. Where atoms come too close, a line joins them. Computed with the limits of the table in @sec:pep-bumps.
:::

In 1963 Ramachandran, Ramakrishnan and Sasisekharan in Madras, now Chennai, made a list of the smallest distances that they had found in crystals of small molecules [@ramachandran1963]. It has two columns. The first is the distance that atoms keep in most crystals. The second is the closest that is seen now and then.

| Pair | Usual limit | Outer limit |
| ------------ | ------------ | ------------ |
| C and C | 3.20 | 3.00 |
| C and O | 2.80 | 2.70 |
| C and N | 2.90 | 2.80 |
| C and H | 2.40 | 2.20 |
| O and O | 2.80 | 2.70 |
| O and N | 2.70 | 2.60 |
| O and H | 2.40 | 2.20 |
| N and N | 2.70 | 2.60 |
| N and H | 2.40 | 2.20 |
| H and H | 2.00 | 1.90 |

Table: The smallest distances between atoms without a bond, in Å [@ramachandran1963].

Now you can do what they did, and a computer does it in a second. Build two links with an α carbon between them. Set φ and ψ. Measure all distances between atoms that are four or more bonds apart. If one is below the outer limit, the pair of angles is out. Then take the next pair. @fig:pep-bump-map is the result.

::: figure fig:pep-bump-map {fig=b1-04-bump-map width=1}
Which pairs of angles fit. *Left:* a residue with a carbon as its side chain. *Right:* glycine. Dark areas fit with the usual limits, light areas only with the outer ones. The white rest is closed. Computed in steps of 2° with the table of smallest distances.
:::

For a residue with a side chain 31 % of all pairs fit, and with the usual limits it is only 12 %. The windows are where the two cards turn their edges away from each other *and* from the side chain. It is a map of a country in which most of the land is under water.

A graph of φ against ψ is called a **Ramachandran plot** [@wikipediaramachandran2026]. Its left edge and its right edge are the same line, since $-180°$ and $+180°$ are the same angle. The upper and the lower edge are also one line. So a window at the upper left can go on at the lower left.

## The measured angles {#sec:pep-measured}

The map comes from balls and distances. Does a real protein obey it? @fig:pep-measured has the angles of ubiquitin. The first residue has no φ and the last one has no ψ, so there are 74 points.

::: figure fig:pep-measured {fig=b1-04-ramachandran-measured width=0.95}
The 74 pairs of angles in ubiquitin, computed from 1UBQ, on the map for a residue with a side chain. Rings are glycine. Two crowds stand out, one at the upper left and one below the middle at the left.
:::

They do not fill the windows evenly. There are two crowds. One is near $\varphi = -110°$ and $\psi = +135°$, and the other is near $-65°$ and $-40°$. When many residues *in a row* have the same pair, the chain gets a regular shape, and the next section is about these two shapes.

Look also at what does not fit. When each residue is judged by the map for its kind, 65 of the 74 lie in a window and nine lie outside. All nine miss by less than 0.1 Å, and mostly at one contact, between the H on the next nitrogen and the nitrogen before. Is the protein wrong, or the map? The map. Atoms are no steel balls. They can be pressed a little, at a small price, and a folded protein can pay it. A map with sharp edges is a good first answer and not a law.

## The two that are different {#sec:pep-gly-pro}

Seven of the 74 points have a positive φ (@fig:pep-glycine). Four of these seven are glycine, though only six of the 76 residues of ubiquitin are glycine. Why?

::: figure fig:pep-glycine {fig=b1-04-glycine-goes-anywhere width=0.95}
The seven residues of ubiquitin with a positive φ, with their names, on the map for glycine. The light areas open only when there is no side chain.
:::

Glycine has an H where the others have a carbon. The contacts of this carbon close most of the right half of the map. Without it 56 % of all pairs fit, nearly twice as many. And because glycine has no hand, its map looks the same when you turn the page by half a turn. So glycine sits where a chain has to make a sharp turn, and there no other residue can take its place without a price. If you look at the same protein in two animals and find a glycine that never changes, this is often the reason.

Proline is the opposite. Its side chain is tied back to its own N, and the ring holds φ near $-60°$. In ubiquitin the three prolines have $-55°$, $-57°$ and $-57°$. Its N has no H either. Glycine is the loosest corner in a chain, and proline is the stiffest one.

::: check chk:two-free-angles
1. Which bond belongs to φ and which one to ψ? Say it with the names of the atoms.
2. @fig:pep-check-place has four points without names. Which one would you expect for glycine, and which one for proline?
3. Why does the first residue of a chain have no φ?
4. A residue has $\varphi = -178°$ and another one $+179°$, with the same ψ. How far apart are they?
:::

::: figure fig:pep-check-place {fig=b1-04-check-place-a-residue width=0.85}
For check question 2. Four residues, *a* to *d*, on the map for a residue with a side chain.
:::
