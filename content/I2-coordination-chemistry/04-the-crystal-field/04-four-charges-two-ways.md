---
title: Four Charges, Two Ways
---

Six charges are not the only case. In @sec:wer-two-to-nine there were ions with four neighbours. Four points can stand round a metal in two ways that matter: at the corners of a tetrahedron, or in a flat square. The model gives a different picture for each, and none of the two is new. You can make both out of things that you have.

## Half a cube {#sec:cfs-half-a-cube}

A tetrahedron is hard to draw on axes. There is a trick: put it into a cube.

::: figure fig:cfs-cube {fig=i2-04-cube-with-half-its-corners width=1}
Left eight charges on the corners of a cube. Right every second corner is empty, and the four that stay form a tetrahedron. The axes x, y and z go through the middles of the faces, so no charge lies on an axis.
:::

Now ask the old question. Which cloud aims at a charge? In the octahedron the charges stood on the axes. Here they stand at the corners, as far from the axes as they can be. The clouds with lobes *on* the axes aim at the middle of an empty face. That ought to be cheap.

And the three with lobes between the axes? They aim at the middle of an edge. That is not a corner either. But it is nearer.

::: figure fig:cfs-angles {fig=i2-04-no-cloud-aims-well width=1}
How far a lobe misses the nearest corner. Left a cloud of the group of three, seen from the side: the lobe misses by 35.3°. Right a cloud of the group of two: it misses by 54.7°.
:::

So nobody aims well. The three miss by 35.3° and the two miss by 54.7°. This one drawing explains two things at once.

- *The order is turned over.* The three aim nearer to the charges, so the three go up. The two go down.
- *The gap is smaller.* The difference between "misses a little" and "misses more" is less than the difference between "aims at" and "aims between". And there are only four charges in place of six.

## Four ninths {#sec:cfs-four-ninths}

How much smaller? The five clouds are made of squares such as $x^2 - y^2$. Where an electron is likely to be goes with the square of that, so the fourth powers $x^4$, $y^4$ and $z^4$ come in. They are all that we need.

::: derivation der:cfs-four-ninths (From six charges on the axes to four on corners)
*Step 1: a number for each direction.* A charge stands in the direction $(x, y, z)$, a line of length 1 from the metal. For this direction take
$$q = x^4 + y^4 + z^4 - \tfrac{3}{5}.$$

*Step 2: why take $\tfrac35$ away?* If you take the mean of $x^4 + y^4 + z^4$ over all directions of a ball, you get exactly $\tfrac35$. A charge that is spread over a ball makes no gap. So we take away what the ball would have, and only the difference counts. Without this step the result would be wrong.

*Step 3: six on the axes.* For one of them $q = 1 - \tfrac35 = \tfrac25$. For all six, $6 \times \tfrac25 = \tfrac{12}{5}$.

*Step 4: one corner of a cube.* Here $x^2 = y^2 = z^2 = \tfrac13$. So $x^4 + y^4 + z^4 = 3 \times \tfrac19 = \tfrac13$, and $q = \tfrac13 - \tfrac35 = -\tfrac{4}{15}$. The minus sign says that the order is turned over. The size is two thirds of $\tfrac25$.

*Step 5: four corners.* $4 \times (-\tfrac{4}{15}) = -\tfrac{16}{15}$. At the same distance and with the same charge the ratio is
$$-\tfrac{16}{15} : \tfrac{12}{5} = -\tfrac{4}{9} = -\qty{0.444}{}.$$

*Step 6: a cube.* Eight corners give twice as much, $-\tfrac89 = -0.889$.
:::

::: lean der:cfs-four-ninths
**A computer checked this.** Lean checked the sums of steps 3 to 6: $\tfrac{12}{5}$, $-\tfrac{16}{15}$, and the ratios $-\tfrac49$ and $-\tfrac89$. That the number $q$ stands for the push of a charge on the five clouds went in as it is. The mean $\tfrac35$ of step 2 went in as it is, too.
:::

There is a second way to the same numbers, longer and without the trick: take each of the five clouds, add up the push of each charge on it, and compare. We did this with a computer for this chapter. It gives −0.444 and −0.889.

You can remember it as two times two thirds. There are four charges in place of six, which is $\tfrac23$. Each of them stands in a place that counts $\tfrac23$ as much. And $\tfrac23 \times \tfrac23 = \tfrac49$.

::: law law:cfs-tetrahedron (Four corners of a cube) {lean="none: a rule with the reason in the derivation above"}
With the same charges at the same distance, the d levels of a tetrahedron are turned over against those of an octahedron, and the gap is

$$\Delta_\mathrm{t} = \tfrac49\,\Delta_\mathrm{o}.$$

No real complex must obey this number, because real ligands do not come at the same distance with four and with six.
:::

::: figure fig:cfs-turned-over {fig=i2-04-tetrahedron-turns-it-over width=1}
Octahedron and tetrahedron on one scale. The mean is the same line for both. In the tetrahedron the three lie at +0.18 and the two at −0.27, in gaps of the octahedron.
:::

The mean stays here too. Three go up, so they go up less: $3 \times 0.178 - 2 \times 0.267 = 0$. Note the names: $\mathrm{t_2}$ and $\mathrm{e}$, without the small g. This g belongs to shapes that look the same when each point is moved through the middle to the other side. A tetrahedron does not.

::: pitfall
"In a tetrahedron the three aim *at* the ligands." They only aim nearer. No d orbital aims straight at a corner of a cube. This is also why the gap of a tetrahedron is small.
:::

## Cobalt, blue and pink {#sec:cfs-cobalt}

::: figure fig:cfs-cobalt {fig=i2-04-cobalt-chloride-four width=1}
Two ions of cobalt(II) with the same seven d electrons. Left four chlorides in a tetrahedron [@cod2107224], right six water in an octahedron [@cod2204139]. Under them the measured gaps [@libretextscrystalfield2022].
:::

::: example ex:cfs-cobalt-four-against-six (Is it four ninths?)
*The question.* $\ce{[CoCl4]^2-}$ has 3300 and $\ce{[Co(H2O)6]^2+}$ has $\qty{9300}{cm^-1}$. Does this test the rule?

*The ratio.* $3300/9300 = 0.35$.

*Compare.* The rule says 0.44. That is near, and it is tempting to say "roughly right" and go on.

*Do not.* The rule speaks of the *same* ligand at the *same* distance. Here chloride stands against water, and 227 pm against 206 to 210 pm. Two things have changed besides the shape. The two numbers agree in one point only: the gap with four neighbours is much smaller. For a real test one would need four and six of one ligand at one distance.
:::

The small gap has a consequence that you can keep for later. In a tetrahedron the step to the upper shelf is cheap. No electron has to take a place beside a partner to avoid it. Chapter 6 uses this.

## Two go away {#sec:cfs-two-go-away}

Now the square. Begin with the octahedron, and let two charges go away, the one above and the one below. Four stay in the plane of x and y. Look at the five clouds and foretell what each does.

- Clouds with lobes near z lose a push. They go down. This is above all $\mathrm{d}_{z^2}$, and a little also $\mathrm{d}_{xz}$ and $\mathrm{d}_{yz}$.
- Clouds that lie flat in the plane keep their four charges. Against the *mean* they go up.

::: figure fig:cfs-pull {fig=i2-04-pull-two-away width=1 interactive=pull-two-away}
The five levels while two charges go away along z. Left all six stand at the distance 1. The mean is kept at zero. The column "gone" has the values for a square. Computed with point charges and a cloud of nickel(II); it is a model and no measurement.
:::

Two shelves have become four levels. Follow the violet pair from the left. It parts at once, because $\mathrm{d}_{z^2}$ and $\mathrm{d}_{x^2-y^2}$ were equal only as long as z was like x and y. When the two charges are 1.13 times as far as the others, $\mathrm{d}_{z^2}$ has already fallen below $\mathrm{d}_{xy}$.

::: figure fig:cfs-square {fig=i2-04-square-in-four-levels width=1}
From the octahedron to the square, computed with charges. The top level stands by itself. The distance to the next one is again exactly one $\Delta_\mathrm{o}$.
:::

Two things in this picture are firm and one is not.

*Firm:* $\mathrm{d}_{x^2-y^2}$ is at the top, by itself. *Firm:* it lies one whole $\Delta_\mathrm{o}$ above $\mathrm{d}_{xy}$. Both clouds lie flat in the plane and have the same shape, so the two charges on z push them equally. When they go, both lose the same, and the distance stays.

*Not firm:* the order of the lower ones. With the cloud that we took, $\mathrm{d}_{z^2}$ comes out lowest. With a cloud of another size, $\mathrm{d}_{xz}$ and $\mathrm{d}_{yz}$ may lie below it. You will see both orders in books. Neither of them is a law.

::: figure fig:cfs-nickel-flat {fig=i2-04-nickel-cyanide-flat width=1}
A flat square that exists: $\ce{[Ni(CN)4]^2-}$ in a crystal, seen from above and from the side. No atom of the ion is more than 4 pm out of the plane [@cod1527717]. The ion is shown here as a shape and nothing more; its salts are poisonous.
:::

Nickel(II) has eight d electrons. Four levels below take two each, and that is eight. The top one stays empty. So a square with a high, lonely top level suits an ion with eight electrons well, and flat complexes are found above all with d⁸: nickel(II), palladium(II), platinum(II). This is a hint and not a proof. When it is enough, and when nickel(II) prefers six neighbours, needs the price of a pair, and so it waits for Chapter 6.

::: figure fig:cfs-check-levels {fig=i2-04-check-which-shape-which-levels width=1}
For @chk:cfs-levels. Three patterns, all with the same charges at the same distance. The broken line is the mean.
:::

::: check chk:cfs-levels
@fig:cfs-check-levels has an octahedron, a tetrahedron and a square, without names.

1. Which is which? Give one sign for each.
2. In which one is the highest level furthest from the mean?
3. In pattern A, which orbitals are the two lower ones?
4. Add up the five levels in A in your head, without numbers. Why must the three upper ones lie nearer to the mean than the two lower ones?
:::
