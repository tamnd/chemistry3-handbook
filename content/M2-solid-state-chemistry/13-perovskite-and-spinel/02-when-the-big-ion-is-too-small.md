---
title: When the big ion is too small
---

Strontium fits. But chemists have put calcium, barium, lead and many other ions into the same room. They cannot all have the right size. Can you say from a table of radii who fits, and what happens if one does not?

## Two distances that must agree {#sec:pvk-two-distances}

The cube has one edge and no other number. All distances in it follow from this edge. That is the whole trouble. Two pairs of neighbours want to have a say, B with X and A with X, and there is only one edge to choose.

Look at @fig:pvk-two-diagonals. Along the edge of the cell the ions stand in the order B, X, B. Along the diagonal of a face, half a cell higher, they stand in the order A, X, A.

::: figure fig:pvk-two-diagonals {fig=m2-13-two-diagonals width=1}
Two floors of the cube. Left: the floor of the B ions, where B and X touch along the edge. Right: the floor of the A ions, half an edge higher, where A and X touch along the diagonal.
:::

::: derivation der:pvk-factor (Where the root of 2 comes from) {lean="none: two lengths in one square, compared by a division"}
**Along the edge.** If B and X touch, the edge holds two of these distances:
$$ a = 2\,(r_\mathrm{B}+r_\mathrm{X}) . $$

**Along the diagonal.** If A and X touch, the diagonal of the face, $\sqrt2\,a$, holds two of the others:
$$ \sqrt2\,a = 2\,(r_\mathrm{A}+r_\mathrm{X}) . $$

**Both at once.** Put the first into the second. Both can be true only if
$$ r_\mathrm{A}+r_\mathrm{X} = \sqrt2\,(r_\mathrm{B}+r_\mathrm{X}) . $$

**If it is not so.** Divide the left side by the right side. The number that you get says how far the ions are from the perfect fit.
:::

::: definition def:pvk-tolerance (Tolerance factor) {lean="none: a definition; the division is derived above"}
The **tolerance factor** of Goldschmidt is
$$ t_\mathrm{G} = \frac{r_\mathrm{A}+r_\mathrm{X}}{\sqrt2\,(r_\mathrm{B}+r_\mathrm{X})} . $$ {#eq:pvk-tolerance}
It is 1 if both pairs of ions touch in the same cube. It is less than 1 if the A ion is too small for its room, and more than 1 if it is too large.
:::

Victor Goldschmidt gave this number in 1926 [@goldschmidt1926]. He needed no crystal for it, only a table of radii. Papers write it as $t$. In this book $t$ stays the time, so the factor has his letter.

::: example ex:pvk-three-factors (Three titanates)
*The question.* How well do calcium, strontium and barium fit into the frame of titanium and oxygen?

*The radii.* With twelve neighbours Ca²⁺ has 134, Sr²⁺ 144 and Ba²⁺ 161 pm. Ti⁴⁺ with six has 60.5, and oxide has 140 pm.

*The lower part* is the same for all three: $\sqrt2\,(60.5+140) = 283.5$ pm.

*The factors.*
$$ \frac{134+140}{\qty{283.5}{}} = \qty{0.966}{}\text{, }\qquad \frac{144+140}{\qty{283.5}{}} = \qty{1.002}{}\text{, }\qquad \frac{161+140}{\qty{283.5}{}} = \qty{1.062}{} . $$

*What it says.* Strontium fits nearly perfectly. Calcium is 3 percent too small and barium 6 percent too large. This does not sound like much. In the next two sections you see what the 3 percent and the 6 percent do.
:::

## What can a small ion do? {#sec:pvk-lean}

Calcium wants its oxide ions at $134+140 = 274$ pm. A straight cube built from titanium and oxygen would offer 283.5 pm. On the first page you chose between three ways out.

*The ion rattles.* Then it is too far from all twelve neighbours. For two ions of opposite charge distance costs energy. No crystal pays this if there is another way.

*All bonds get shorter.* Then the octahedra must shrink too. But titanium and oxygen touch already. Pressing two ions into each other costs energy at once and steeply (@sec:hld-three-terms).

*The octahedra lean.* Take hold of one octahedron and turn it a little. It holds its neighbours at the corners, so they must turn too, each against the next. Nothing in an octahedron is bent, and no bond in it gets longer. Only the *links* between two octahedra are no longer straight. And the room between them gets narrower.

::: figure fig:pvk-lean-until-it-fits {fig=m2-13-lean-until-it-fits width=1 interactive=lean-until-it-fits}
One floor of the frame from above, drawn for three sizes of the big ion. The octahedra keep their size. The smaller the ion, the more they lean, and four of the walls come closer while four others move away.
:::

::: definition def:pvk-tilt (Tilt) {lean="none: a definition, with nothing to prove"}
A **tilt of octahedra** is a turn of the octahedra in a frame, each against its neighbours, with the corners still shared. The angle B-X-B at a shared corner is 180° in the straight frame and smaller in a tilted one.
:::

The lean costs nearly nothing for the octahedra, and the big ion gains. That is why it wins. How far must they go? You can compute it for the simplest lean, where all octahedra turn about one axis.

::: derivation der:pvk-lean (How far the octahedra lean) {lean="none: a distance in a plane, and the double angle of the sine"}
**Set it up.** Look from above, as in @fig:pvk-lean-until-it-fits. Let $d$ be the distance from B to X. Each octahedron is turned by the angle $\theta$, its neighbours by $-\theta$. The middles of two neighbours are now $2d\cos\theta$ apart.

**The nearest walls.** The A ion sits half a floor higher, at the height $d$. Seen from above, the nearest oxide ions of the floor are at the distance $d\,(\cos\theta-\sin\theta)$ from it, and the next ones at $d\,(\cos\theta+\sin\theta)$.

**The distance.** With Pythagoras the nearest X ions are at
$$ L = d\,\sqrt{1+(\cos\theta-\sin\theta)^2} = d\,\sqrt{2-\sin2\theta} . $$

**Read the angle.** Solve for it:
$$ \sin 2\theta = 2-\left(\frac Ld\right)^2 . $$ {#eq:pvk-lean}

**Put the factor in.** If the ions touch, $L = r_\mathrm{A}+r_\mathrm{X}$ and $d = r_\mathrm{B}+r_\mathrm{X}$, so $L/d = \sqrt2\,t_\mathrm{G}$, and $\sin2\theta = 2\,(1-t_\mathrm{G}^2)$. For $t_\mathrm{G} = 1$ there is no lean.
:::

Put in $t_\mathrm{G} = 0.966$: $\sin2\theta = 0.134$, and $\theta = 3.8°$. So we expect a small lean of about 4 degrees. Is it so?

## Measured: calcium has eight friends {#sec:pvk-measured}

Two researchers measured the places of all ions in calcium titanate [@cod1567488]. The cell is a box with the edges 537.89, 543.61 and 763.88 pm, and it holds four formula units. So it is no simple cube.

::: example ex:pvk-tilt (A lean in a list of distances)
*The question.* What do the distances say about the shape of the frame?

*From titanium:* two oxide ions each at 195.1, 195.3 and 196.1 pm. The octahedron is regular within half a percent. It has not been bent.

*The link.* The angle Ti-O-Ti is 155.6° for one kind of oxygen and 156.0° for the other. In a straight frame it would be 180°. For a simple lean the link is $180°-2\theta$, so the lean is about 12° and not 4°.

*From calcium,* in pm:

| Near | Far |
| ------------------------------ | --------------- |
| 235.3, 237.2 (two), 247.0, 261.1 (two), 266.8 (two) | 303.7, 305.7, 323.9 (two) |

*Compare.* In a straight cube with the same octahedra, all twelve would be at $\sqrt2\cdot195.5 = 276.5$ pm.

*What it says.* Eight oxide ions have come near, and four have gone away. Calcium no longer has twelve neighbours. It has eight.
:::

::: figure fig:pvk-distances-of-calcium {fig=m2-13-distances-of-calcium width=1}
The twelve oxide ions around calcium. Above: a straight cube with the same octahedra. Below: the measured crystal [@cod1567488]. The number under a mark says how many ions have this distance.
:::

Why did we foretell 4 degrees and find 12? Because we took the radius for twelve neighbours, and calcium did not keep twelve. With eight it has only 112 pm, and it wants its oxide ions at 252 pm. Put $L = 252$ and $d = 195.5$ into @eq:pvk-lean: $\sin2\theta = 0.338$, so $\theta = 9.9°$. This is much nearer. The rest is the real crystal, which leans about more than one axis.

Here is something to keep. A small change pulls itself on. The ion comes closer to some neighbours, loses the others, and with fewer neighbours it is content with a shorter distance still.

And the third way out of the first page? The bonds from titanium to oxygen have not become shorter. But the crystal has. Each unit takes 55.84 million pm³, and the straight cube would need 59.78 million. So leaning saves 7 percent of the space. (If you chose the lean, you were right. If you said that the crystal gets smaller, you saw the result and not the way.)

## Does the factor foretell a perovskite? {#sec:pvk-how-good}

Goldschmidt used his number for a bold question. Give me three ions, and I tell you if they make a perovskite. For ninety years people used the rule with a few examples. In 2019 seven researchers put it to a test [@bartel2019]. They collected 576 solids ABX₃ whose structure somebody had measured. Of them, 313 are perovskites and 263 are not. Each solid has its three radii in a table, and this table is open to all. So we could count again.

::: figure fig:pvk-factor-of-many {fig=m2-13-factor-of-many width=1}
All 576 solids on the scale of the tolerance factor, in five rows for five negative ions. Above the line of a row: perovskites. Below it: solids with another structure. The dotted lines are the best limits of the paper, 0.825 and 1.059.
:::

::: example ex:pvk-how-good (How often is it right?)
*The question.* A rule says: perovskite, if the factor lies between 0.825 and 1.059. How good is it?

*Count.* We computed the factor of all 576 solids and sorted them.

| | Perovskite | Other structure |
| ------------------- | -----: | -----: |
| factor inside the limits | 295 | 133 |
| factor outside | 18 | 130 |

*The hits.* $295+130 = 425$ of 576, and this is 74 percent.

*Is this a lot?* Compare with a rule that needs no radius at all: "it is always a perovskite". It would be right for 313 of 576, and this is 54 percent. So the factor knows something, but it does not know enough.

*A famous miss.* Barium titanate has a factor of 1.06 and lies just outside. The rule says no. It is one of the best known perovskites of all.
:::

Now look at the rows one by one (@fig:pvk-right-and-wrong). For oxides the rule is right for 83 percent. For iodides it is right for 33 percent, and a coin would do better. A mean over all solids hides this.

::: figure fig:pvk-right-and-wrong {fig=m2-13-right-and-wrong width=1}
How often two rules are right: the factor of 1926 with its best limits, and a newer number of 2019 with the letter τ [@bartel2019]. Counted by us from the table of 576 solids.
:::

What goes wrong? Take the 48 oxides that have a good factor and are no perovskites. In 37 of them the B ion is smaller than 58 pm. That is the smallest ion that can touch six oxide ions at once (@der:hol-sizes). Carbon in $\ce{MgCO3}$, boron in $\ce{YBO3}$ and silicon in $\ce{ZnSiO3}$ would rattle in an octahedron. They take three or four neighbours, and then there is no frame of octahedra to lean. The factor cannot see this, because it asks only if A and B fit *each other*.

So a good factor is a condition and not a proof. Take the 72 solids with a factor between 0.97 and 1.03, all of them a nearly perfect fit. Of these, 25 are no perovskites. $\ce{CsCrCl3}$ has a factor of exactly 1.00, and it is not one.

And below the limits? If A is as small as B, it needs no large room. Then both ions sit in octahedra. Lithium niobate, $\ce{LiNbO3}$, has the factor 0.80 and another structure. Above the limits the big ion pushes the frame apart, and often the octahedra share faces instead of corners [@wikipediatolerancefactor2026].

::: figure fig:pvk-check-which-leans {fig=m2-13-check-which-leans width=1}
For the check: three solids with their radii. The oxide ion has 140 pm.
:::

::: check chk:when-the-big-ion-is-too-small
1. Compute the factors of the three solids in @fig:pvk-check-which-leans. Which frame leans most, and which is nearly straight?
2. In a perovskite the angle B-X-B is 164°. How large is the lean, if all octahedra turn about one axis?
3. A friend says: "Its factor is 0.99, so it must be a perovskite." What do you answer, and what do you ask about the B ion?
:::
