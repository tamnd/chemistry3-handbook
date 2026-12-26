---
title: Which metals do it
---

The theorem needs equal levels that are unequally filled. For an octahedron you can find all cases by counting to ten.

## A list of fillings {#sec:brk-fillings}

::: example ex:brk-list-of-fillings (From one d electron to ten)
*The two shelves.* $\mathrm{t_{2g}}$ has three places and lies low. $\mathrm{e_g}$ has two places and lies high. How to find the number of d electrons is in @law:cfs-count-the-d.

*Many single electrons.* When the gap is small, each orbital gets one electron before any orbital gets two (@ex:cfs-electrons-of-seven-ions). Go through the numbers.

- d¹ and d²: one and two electrons in the lower shelf. Unequal.
- d³: one in each of the three. Equal, and the upper shelf is empty.
- d⁴: three below and *one above*. The pair is unequal.
- d⁵: one in each of the five. Equal.
- d⁶ and d⁷: four and five below, two above. Only the lower shelf is unequal.
- d⁸: six below, two above. Equal.
- d⁹: six below and *three above*. The pair is unequal.
- d¹⁰: all full. Equal.

*Paired electrons.* When the gap is large, the lower shelf is filled first. d⁴ and d⁵ have four and five electrons in it: unequal. d⁶ has six: equal. d⁷ has six and *one above*: the pair is unequal.
:::

Now sort the cases by strength. Look at the front clouds of the ligands, which push most. The pair $\mathrm{e_g}$ has the strength 3 and points at the ligands. When a ligand moves, the pair feels it at once, and the slope is large. The set $\mathrm{t_{2g}}$ has the strength 0. It looks between the ligands and meets only their side clouds. Its slope is not zero, but it is small. The lecture says the same: the effect of an open $\mathrm{t_{2g}}$ shelf is much smaller [@ceulemans2023].

::: figure fig:brk-row {fig=f7-12-fillings-in-a-row width=1}
The effect in an octahedron, from one d electron to ten: none, weak and strong. The word *weak* does not mean that the theorem does not hold. It means that you may not see it.
:::

With many single electrons there are two strong cases, d⁴ and d⁹. Copper(II) is d⁹. This is the answer to the question from the opening. Nickel(II) is d⁸ and zinc(II) is d¹⁰, and their shelves are filled equally.

*And the hole?* With three electrons in the pair it is the empty place that decides. In a long octahedron $z^2$ lies lower and gets two electrons, and $x^2-y^2$ gets one. Count the slopes of @eq:brk-two-slopes for a long shape: $2\cdot(-3aq) + 3aq = -3aq$. For a flat shape $x^2-y^2$ lies lower and gets two, and you win the same amount. Three electrons have the same slope as one.

## What the crystals say {#sec:brk-crystals}

Here is a good row for a test. Six metals form crystals of one family, $\ce{(NH4)2M(SO4)2.6H2O}$. In each of them a metal ion M with two positive charges has six water molecules round it. The six stand in three pairs, because the metal sits at a centre of the crystal. So each metal has three distances. We computed them from the records of an open database [@cod2310445; @cod2310448; @cod2204139; @cod2009678; @cod2019135; @cod7231661].

::: figure fig:brk-distances {fig=f7-12-long-and-short-bonds width=1}
The three distances from metal to oxygen in six crystals of one family. The hollow mark is their mean. Each mark stands for two water molecules.
:::

*First look.* Five of the six metals have their three marks close together, within 3 to 7 pm. In copper they are spread over 23 pm. The list of fillings puts a strong effect at d⁹ and at no other place in this row. It fits.

*Second look.* Not one of the six is a perfect octahedron. Manganese is d⁵ and zinc is d¹⁰, and still their distances differ by 5 pm. This is not the theorem. The water molecules hold on to sulfate and ammonium ions, and these pull at them in three different ways. The crystal took the moves away before any electron could. *So the theorem does not meet a regular octahedron here.* It meets one that is a little bent already, and copper makes a large difference from a small one.

*Third look.* Iron(II) is d⁶, with a weak effect. Its spread is 6.8 pm, the second largest. Is this the weak effect of $\mathrm{t_{2g}}$? Perhaps. But cobalt(II), d⁷, should show one too, and it has 4.0 pm, less than manganese with its 5.0. The neighbours in the crystal make spreads of this size without any help. One number that fits is no proof.

*Fourth look.* Copper has not two far neighbours and four near ones. It has three different distances: 196.6, 208.6 and 220.0 pm. The theorem never promised two and four. It said that the regular shape is left. And three measured lengths can be a mean over many ions themselves (@sec:brk-mean). These numbers by themselves do not say it.

::: remark
A second row tells the same. The difluorides of the metals from chromium to zinc are crystals in which six fluoride ions stand round each metal. Two of them are out of the row, with four short distances and two long ones. They are those of chromium(II) and copper(II) [@ceulemans2023]. These two are d⁴ and d⁹, and you had marked them before you saw a crystal.
:::

## The mean looks regular {#sec:brk-mean}

There is a trap in every measurement that sees many molecules at once. If one ion is long along $x$, the next along $y$ and the third along $z$, what does an instrument report that adds them all up?

::: proposition prop:brk-average-stays (The mean gets the moves back) {lean="none: it is the mean over all moves of Chapter 6, used on shapes"}
Let a shape with many moves change in several equal ways, and let all these ways come equally often. Then the mean over all of them has the moves of the old shape.
:::

It is @prop:chr-mean-is-zero once more. A move of the regular octahedron exchanges the three long ones among themselves. It changes the order in the sum and not the sum. So no move changes the mean.

::: figure fig:brk-over {fig=f7-12-mean-over-directions width=1}
Three long octahedra, seen from above, and all three on top of each other. The sum has a quarter turn again. No single one of the three looks like the sum.
:::

For example, take the distances 197, 197 and 236 pm. Each direction has the long distance once in three times. The mean in each direction is $(197 + 197 + 236)/3 = \qty{210}{pm}$. An instrument that sees only the mean reports a regular octahedron with 210 pm. *And no ion in the sample has this distance.*

Now look at the hollow marks in @fig:brk-distances. From manganese to nickel the mean goes down, 218, 213, 209 and 206 pm. Copper has 208 and zinc 209. In the mean copper is no stranger.

## What the theorem does not say {#sec:brk-not-say}

::: misconception mis:brk-how-far (The theorem tells how far the shape changes)
**The idea:** the theorem holds for copper, so its two far ligands stand at a distance that you can find from the theorem.

**What is true:** the theorem says that there is a slope. How far the atoms go is $A/k$ (@sec:brk-spring), and neither $A$ nor $k$ is a matter of symmetry. We know of no study on this idea, so take it as an easy slip.
:::

::: figure fig:brk-error-far {fig=f7-12-error-theorem-says-how-far width=1}
The theorem holds in the same way for all three curves. Where their valleys lie, the slope and the spring decide.
:::

The blue salt of copper shows it. In $\ce{CuSO4.5H2O}$ there are two kinds of places for copper. In one kind the two far neighbours stand at 236 pm, in the other at 241 pm [@cod7061270]. The same metal, the same charge, the same crystal, and two different answers.

So ask five questions when you talk about such a thing, and ask the right one for each answer.

| Question | Who answers? |
| ---------------------- | -------------------------------- |
| Can the shape stay regular? | symmetry and the filling: no, if the shelf is unequally filled |
| Which patterns can begin? | symmetry: those in the products of the row with itself |
| Long or flat? | not symmetry; the small terms |
| How far, and how much is won? | not symmetry; the slope and the spring |
| Along $x$, $y$ or $z$? | not symmetry; the surroundings, or chance |

::: check chk:brk-metals
1. Which filling has $\ce{Cr^2+}$ with many single electrons (four d electrons)? What do you expect for its octahedron?
2. $\ce{Ni^3+}$ has seven d electrons. When is its effect strong, and when is it weak?
3. A solution contains copper ions that change their long axis many times while you measure. You find six equal distances. Is the theorem refuted?
4. In the crystals of @fig:brk-distances zinc has a spread of 5.0 pm. Can the theorem be the reason?
:::
