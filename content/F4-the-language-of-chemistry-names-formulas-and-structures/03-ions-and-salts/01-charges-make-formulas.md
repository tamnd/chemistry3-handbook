---
title: Charges Make Formulas
---

Red, black and black again: @fig:sal-three-iron-oxides shows three powders. Each of them is made of iron and oxygen and of nothing else. "Iron oxide" would be a true label for all three, and it would be useless.

::: figure fig:sal-three-iron-oxides {fig=f4-03-three-iron-oxides width=1}
Three oxides of iron. Under each picture stands the formula that its author gave. The first powder is a pigment and the colour of rust. A magnet picks up the second one. The third one is nearly always a little short of iron.
:::

The formulas tell them apart. One has two irons for three oxygens, one has three for four, one has one for one. Now think of all the others that you could write: $\ce{FeO2}$, $\ce{Fe5O}$, $\ce{Fe3O2}$. No dish in the picture has such a label. So something decides which ratios are allowed. What is it?

Look inside the red powder, in the middle of @fig:sal-three-views. You see two kinds of ions and no molecules. The iron ions have three positive charges each, the oxide ions two negative ones. Go through the picture with a pencil and add up the charges.

::: figure fig:sal-three-views {fig=f4-03-three-views-iron-oxide width=1}
Red iron oxide in three views. The middle panel is a flat sketch, and the ions are not to scale. In the real crystal each iron ion has six oxide ions around it, in space.
:::

There are 12 iron ions, so the positive charges are $12 \times 3 = 36$. There are 18 oxide ions with $18 \times 2 = 36$ negative charges. The sum is zero. That is all there is to the formula: two for three, because $2 \times 3 = 3 \times 2$.

## No salt has a charge {#sec:sal-neutral}

::: law law:sal-neutral (A salt has no net charge) {lean="none: an empirical law; the estimate below shows how good it is"}
In a salt the charges of all ions add up to zero. If a formula unit has $p$ positive ions with $a$ charges each and $q$ negative ions with $b$ charges each, then
$$ p\,a = q\,b. $$ {#eq:sal-neutral}
:::

You may ask how exactly this holds. Could a grain not have a few chloride ions too few? Let us find out what would happen.

::: estimate est:sal-one-in-a-million (One ion in a million is missing)
Take a grain of table salt with a mass of 2.2 mg, about a cube of 1 mm. It holds about $\qty{2.2e-3}{g} / \qty{58.44}{g/mol} = \qty{3.8e-5}{mol}$ of sodium ions, and that is $2.3 \times 10^{19}$ of them.

Now take away one chloride ion in a million. Then $2.3 \times 10^{13}$ positive charges have no partner. Each has the charge $\const{e}$, so the grain has a charge of $\qty{3.6e-6}{C}$.

A ball with the same volume has a radius of 0.62 mm. The field at its surface is the charge divided by the square of the radius, times $\qty{8.99e9}{V.m/C}$. That gives about $\qty{8e10}{V/m}$. Air breaks down and a spark jumps at about $\qty{3e6}{V/m}$. The field of our grain is more than twenty thousand times larger. It would pull charge out of the air, out of the spoon and out of your hand until nothing is left over.
:::

So nobody ever pours a charged salt out of a packet. Even one missing ion in a million is far too many. For the ratio in a formula, zero means zero.

## Two rows of the same length {#sec:sal-tiles}

You can see the ratio before you compute it. Draw each ion as a tile, and make the tile as long as its charge. Positive tiles go into the upper row, negative tiles into the lower one. @fig:sal-charge-tiles has the tiles. A salt is done when both rows end at the same place.

::: figure fig:sal-charge-tiles {fig=f4-03-charge-tiles width=1}
Ions as tiles. The length of a tile is the charge and has nothing to do with the size of the ion. Sodium and chloride match one to one. Calcium needs two chlorides.
:::

Try aluminium and oxygen, $\ce{Al^3+}$ and $\ce{O^2-}$. One tile of 3 stands over one tile of 2, and the upper row sticks out. Add an oxide: now the lower row is too long, 4 against 3. Add an aluminium, then an oxide. @fig:sal-tile-builder shows where it ends. Two tiles of 3 are as long as three tiles of 2, and the formula is $\ce{Al2O3}$.

::: figure fig:sal-tile-builder {fig=f4-03-cross-rule-tiles width=1 interactive=ion-tiles}
Aluminium oxide from tiles. After each step you add a tile to the shorter row. The first place where both rows end together gives the formula.
:::

Look at the numbers in the result. The 3 of aluminium has turned up at the oxygen, and the 2 of oxygen at the aluminium. Many books teach this as a trick: cross the charges. The next lines show why it works, and where it does not.

::: derivation der:sal-cross (The smallest ratio)
We look for the smallest whole numbers $p$ and $q$ with $p\,a = q\,b$. Let $g$ be the greatest common divisor of $a$ and $b$, and write $a = g\,a'$ and $b = g\,b'$. Then $a'$ and $b'$ have no common divisor any more. Divide @eq:sal-neutral by $g$:
$$ p\,a' = q\,b'. $$
The right side can be divided by $b'$, so the left side can be too. Since $a'$ shares no divisor with $b'$, the number $p$ must be a multiple of $b'$. The smallest choice is $p = b'$, and then $q = a'$:
$$ p = \frac{b}{g}, \qquad q = \frac{a}{g}. $$ {#eq:sal-cross}
:::

::: lean der:sal-cross
**A computer checked this.** Lean checked that a salt is neutral exactly when $p$ and $q$ are the same multiple of $b/g$ and $a/g$. So there is one smallest pair, and each other neutral pair repeats it. The charges of the ions went in as they are. That a formula shows the smallest pair is a rule of the language of chemistry, and not a result.
:::

When $a$ and $b$ have no common divisor, $g = 1$ and the charges cross over. For aluminium oxide $g = 1$, so $p = 2$ and $q = 3$. For magnesium oxide, with $\ce{Mg^2+}$ and $\ce{O^2-}$, crossing would give $\ce{Mg2O2}$. Here $g = 2$, and one to one is the smallest ratio.

Is it only a habit to divide by $g$? @fig:sal-smallest-ratio shows a part of the crystal of magnesium oxide. Each magnesium ion has six oxide ions around it, all at the same distance. No pair stands apart, and no group of four either. A formula $\ce{Mg2O2}$ would say that there is something with four ions in the crystal. There is not, so the formula gives the ratio and no more.

::: figure fig:sal-smallest-ratio {fig=f4-03-smallest-ratio width=1}
A part of the crystal of magnesium oxide. The formula could be cut out of it in many ways, and the ratio is always one to one. The ions are drawn small, so that you can look through.
:::

::: example ex:sal-aluminium-sulfide (From ions to a formula)
*Aluminium and sulfur.* The ions are $\ce{Al^3+}$ and $\ce{S^2-}$. Here $a = 3$, $b = 2$ and $g = 1$. So $p = 2$ and $q = 3$, and the formula is $\ce{Al2S3}$. Check: $2 \times 3 - 3 \times 2 = 0$.

*Calcium and oxygen.* The ions are $\ce{Ca^2+}$ and $\ce{O^2-}$. Here $g = 2$, so $p = 1$ and $q = 1$. The formula is $\ce{CaO}$, and $1 \times 2 - 1 \times 2 = 0$.

*Magnesium and nitrogen.* With $\ce{Mg^2+}$ and $\ce{N^3-}$ we have $a = 2$, $b = 3$ and $g = 1$. The formula is $\ce{Mg3N2}$. Check: $3 \times 2 - 2 \times 3 = 0$.
:::

The positive ion comes first in the formula, and the charges are not written. They cancel, and a reader who knows the ions can put them back.

## Where the charges come from {#sec:sal-usual}

All of this needs one input: the charge of each ion. For the main groups the periodic table gives it, as @fig:sal-ion-charges shows. Atoms of group 1 lose one electron, those of group 2 lose two, and aluminium loses three. On the other side fluorine and its group take one, oxygen and sulfur two, nitrogen three.

::: figure fig:sal-ion-charges {fig=f4-03-ion-charges width=1}
The usual charges of the ions of the main groups, and of three metals that nearly always form the same ion: silver, zinc and cadmium. The table leaves the other fields empty, because most of these elements form no simple ion, or more than one. Iron is one of them.
:::

The reason is in the energies of the electrons, and Volume P1, Chapter 9, has the account for table salt. There you also find what this chapter uses without a new word: what an ionic bond is, and why no molecule NaCl sits in the crystal. For naming, it is enough that you know the table or can read it.

::: pitfall
The number in a formula and the number at an ion say different things. In $\ce{Al2O3}$ the small 2 counts aluminium ions. In $\ce{Al^3+}$ the raised 3 counts charges. A sign, plus or minus, always goes with a charge and never with a count.
:::

## Where whole numbers stop {#sec:sal-not-whole}

Look at the third powder in @fig:sal-three-iron-oxides once more. We wrote FeO, one to one. In 1933 two researchers studied samples of this oxide with X-rays. The compositions go from $\mathrm{Fe_{0.911}O}$ to $\mathrm{Fe_{0.944}O}$ [@jette1933]. So for 1000 oxide ions there are only 911 to 944 iron ions.

Does this break @law:sal-neutral? It would, if all iron ions had two charges. In the real crystal some of them have three. Each pair of $\ce{Fe^3+}$ does the work of three $\ce{Fe^2+}$ and leaves one place empty. The sum of the charges is still zero. What failed is our hope that the ratio is a ratio of small whole numbers. For most salts it is, and FeO is a formula for an ideal crystal.

::: check chk:charges
1. Write the formula of the salt of $\ce{K+}$ and $\ce{S^2-}$, and that of $\ce{Al^3+}$ and $\ce{F-}$.
2. Somebody writes $\ce{Ca2O2}$ for calcium oxide. The charges add up to zero. What is wrong?
3. An ion $\ce{X^3+}$ forms a salt with chloride. How many chloride ions belong to one $\ce{X^3+}$, and why does the size of X not matter?
4. In a sample of magnesium chloride there are $6 \times 10^{20}$ chloride ions. How many magnesium ions are there?
:::
