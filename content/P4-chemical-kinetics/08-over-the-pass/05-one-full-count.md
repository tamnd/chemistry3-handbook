---
title: One full count
---

An atom of hydrogen meets a molecule of hydrogen. How often does it take one of the two atoms away? We now go the whole way from the map to a number that a flask can check. Nothing is fitted. All that goes in is the height of the pass, its shape, and the mass of an atom.

## The threshold {#sec:pas-threshold}

First the height. On the best surface that we could read, the pass of $\ce{H3}$ is 9.61 kcal/mol above the valley, 40.2 kJ/mol [@boothroyd1996]. Our own map gives 40.6 with the larger set of functions. The 0.4 kJ/mol between them shows what our set of functions still misses, and we take the published value.

But no molecule sits on the floor of its valley. A bond swings even in its lowest state, and this costs energy (@fig:pas-hydrogen-atom-comes). In $\ce{H2}$ the lowest swing costs 26.3 kJ/mol. At the pass the old swing is gone. Three weaker ones have taken its place: both outer atoms move away from the middle and back, and the row bends, in two directions. Together they cost 23.0 kJ/mol.

So the lowest state at the pass lies
$$ E_0 = \qty{40.2}{} + \qty{23.0}{} - \qty{26.3}{} = \qty{36.8}{kJ/mol} $$
above the lowest state of the valley (with the numbers before rounding). The molecule pays 3 kJ/mol less than the map says, because its bond is already loose at the pass.

::: figure fig:pas-hydrogen-atom-comes {fig=p4-08-hydrogen-atom-comes width=1}
The energy along the way for $\ce{H + H2}$. The curve is the surface: 40.2 kJ/mol at the top. The short lines are the lowest states, with their swings: 26.3 above the valley and 23.0 above the pass. From one to the other it is 36.8 kJ/mol, the threshold.
:::

::: figure fig:pas-three-hydrogens-swing {fig=p4-08-three-hydrogens-swing width=1 interactive=three-hydrogens-swing}
The motions of three hydrogen atoms at the pass. In the first, the outer atoms go out and in together. In the second, the row bends (there are two of these, up and down, and forward and back). In the third, the middle atom goes from one partner to the other, and nothing pulls it back: this is the way over. On the web page you choose a motion, push the atoms along it, and see what the energy does.
:::

Our computation gives the stiffness of each motion from the curves of the map near the pass. The first motion has 2054 waves per centimetre and each bend 892. The third has no frequency, because no force pulls it back. If you compute one all the same, you get the root of a negative number, $1499\,\mathrm{i}$. A program marks a pass in this way: *exactly one imaginary frequency*.

## Factor by factor {#sec:pas-factor-by-factor}

Now the counts. The rate constant of @eq:pas-count is a product, and each kind of motion gives one factor. We take 300 K.

::: example ex:pas-hydrogen (The constant of H + H₂ from nothing but the surface)
*1. The number in front.* $k_\mathrm{B}T/h = \qty{6.25e12}{1/s}$.

*2. Two ways.* The atom can take the left or the right one of the two atoms. The factor is 2.

*3. Flying.* Before, two partners fly free. At the pass one body flies. One free motion of two partners against each other is lost, with the mass $\mu = \tfrac{2}{3}m_\mathrm{H}$. The count of P6 gives
$$ \left(\frac{h^2}{2\pi\mu k_\mathrm{B}T}\right)^{3/2} = \qty{1.86e-24}{cm^3}. $$
Read it as a volume. The two count as "together" in a box with an edge of 0.12 nm, out of the whole flask. This is what it costs to meet.

*4. Turning.* A long row of three has more turning states in reach than a short pair: 21.6 against 3.8. The factor is 5.7.

*5. Swinging.* At 300 K almost every swing is in its lowest state. The factor is 1.03.

*6. The height.* $\mathrm{e}^{-36.8/2.494} = 3.9 \times 10^{-7}$.

The product is
$$ k = \qty{6.25e12}{} \times 2 \times \qty{1.86e-24}{} \times \qty{5.7}{} \times \qty{1.03}{} \times \qty{3.9e-7}{} = \qty{5.3e-17}{cm^3/s}, $$
per pair of partners. For one mole of pairs multiply by $6.02 \times 10^{20}$: this is $\qty{3.2e4}{L/(mol.s)}$.
:::

::: figure fig:pas-factors-of-the-count {fig=p4-08-factors-of-the-count width=1}
The factors of @ex:pas-hydrogen on a ruler of powers of ten. Two of them do nearly all the work: the meeting and the height.
:::

Which of the factors is the entropy? Factors 2 to 5 together. At 1 mol/L their product is 0.013, and $R\ln 0.013 = \qty{-36}{J/(K.mol)}$. A line of Eyring through our counts gives −47. The difference has a reason. Factor 3 falls when it gets warmer. This makes the line a little flatter, and a flatter line meets the far axis lower. So this pass of two partners is tight by both numbers, as @sec:pas-sign told you, and now you can see where they come from. Flying free is lost. Turning gives a little back.

## Against the flask {#sec:pas-against-the-flask}

How do you measure a reaction whose product looks like its start? Hydrogen has a mark for you. The two nuclei of $\ce{H2}$ are small magnets, and they can stand in two ways to each other. This makes two kinds of hydrogen, called *ortho* and *para*. One kind does not turn into the other by itself. But when an atom takes one of the two away, the new pair is a new throw of the dice. In warm gas three of four new pairs are ortho. So start with much para-hydrogen, let atoms in, and watch how the para fades. So the constant of the exchange is $\tfrac{4}{3}$ of the constant for para into ortho.

::: figure fig:pas-computed-and-measured {fig=p4-08-computed-and-measured width=1}
The constant of the exchange. Thin line: the count of @ex:pas-hydrogen at other temperatures. Thick line: a full quantum computation of the motion [@lique2014]. Filled dots: measured by Schulz and Le Roy in 1965, read by us from a figure in the same review [@lique2014], good to about 5 percent.
:::

::: example ex:pas-count-against-flask (Good when hot, too small when cold)
| $T$, K | the count, cm³/s | the quantum line, cm³/s | line over count |
| --- | --- | --- | --- |
| 300 | $5.3 \times 10^{-17}$ | $2.8 \times 10^{-16}$ | 5.2 |
| 500 | $1.8 \times 10^{-14}$ | $3.4 \times 10^{-14}$ | 1.9 |
| 1000 | $1.9 \times 10^{-12}$ | $2.0 \times 10^{-12}$ | 1.1 |
| 1500 | $1.2 \times 10^{-11}$ | $9.6 \times 10^{-12}$ | 0.8 |

The dots of the flask lie near the quantum line. At 301 K they give $2.8 \times 10^{-16}$, the same as the line. At 444 K they are about 40 percent below it.
:::

Think about what happened here. A pencil, a map and one formula give the constant of a real reaction at 1000 K to about one part in ten. No rate was measured for it. That is the promise of 1935, and for three atoms it is kept.

And at 300 K the same formula is too small by a factor of five. The error is not in the arithmetic, and it has a direction: the colder, the worse. Something helps the atoms over when it is cold, and it is not in our count.

::: check chk:one-full-count
1. In @fig:pas-check-which-motion, which of the four motions is the way over the pass?
2. Why is the threshold of $\ce{H + H2}$ lower than the height of the surface? What would it need to be higher?
3. Factor 3 of @ex:pas-hydrogen becomes smaller when it gets warmer. Factor 4 hardly changes. Say for both why.
4. Which one factor would you improve first, if the constant is off by a factor of two at 300 K?
:::

::: figure fig:pas-check-which-motion {fig=p4-08-check-which-motion width=1}
For the check question 1. Four motions of three atoms in a row. Arrows show where each atom goes.
:::
