---
title: Stay or Change
---

At the touch the molecule has two ways on. *What decides which one it takes?* In 1932 four people found an answer for the simplest case, each of them separately: Landau, Zener, Stueckelberg and Majorana [@wikipedialandauzenerformula2026]. Their **Landau-Zener formula** has one direction and two straight lines, and still it tells you what counts.

## Two lines that would cross {#sec:ret-two-lines}

Think of two *characters* that the electrons can have. In the first one the second pair binds, as in the bent molecule. In the second one it binds the other way round, as in the straight one. Along a direction of the shape the energy of the first character goes up and the energy of the second goes down. Drawn as lines, they cross.

But the two characters can mix, a little. The strength of this mixing is an energy, $H_{12}$, and we call it the *coupling*. Where the lines cross, the mixing pushes the two curves apart by $2H_{12}$.

::: figure fig:ret-crossing {fig=p9-09-crossing-in-one-dimension width=1}
Two lines with a difference of slopes of 200 kJ/mol for each ångström, and a coupling of 2 kJ/mol. Broken: the two characters. Solid: the two curves that come out when they mix, with a gap of 4 kJ/mol. A molecule that comes along a curve can stay on it and change its character, or it can keep its character and change the curve. A model.
:::

Take the words with care, for they are a trap. Look at a molecule that comes from the left on the *lower* curve, slowly. It stays on its curve, goes over the rounded top and comes down on the other side. Its electrons have had time to rearrange, so it *changes its character*. Now let it come fast. The electrons have no time. The molecule goes straight on, along the broken line, and *keeps its character*. For that it has to jump over the gap to the other curve.

So "to stay" and "to change" depend on what you look at. We ask about the character.

And the dye of the eye? It comes from the left on the *upper* curve, for a photon has put it there. The same words hold. If it keeps its character, it changes the curve and goes down on the far side, to the straight form. If it stays on its curve, it is still excited.

::: law law:ret-landau-zener (Chance to keep the character) {concept=landau-zener-formula lean="none: a formula of physics for a model with two states and one straight way, given and not derived"}
Two states have energies that change along a straight line, with the slopes $s_1$ and $s_2$. They are coupled by a constant energy $H_{12}$. A molecule runs once through the place where they would cross, with the constant speed $v$. The chance that it keeps its character is
$$ P_\mathrm{LZ} = \exp\left(-\frac{2\pi H_{12}^2}{\hbar\,v\,|s_1 - s_2|}\right). $$ {#eq:ret-landau-zener}
:::

All energies are for *one* molecule, in joules, and the slopes are in newtons. If you have kilojoules for each mole, divide by the Avogadro constant first. Do it for the slopes too.

We give the formula and do not derive it. But you can see that it must look like this.

*Coupling zero.* Then the exponent is zero, and $P_\mathrm{LZ} = 1$. Characters that do not know of each other pass through each other.

*Speed zero.* Then the exponent grows without end, and $P_\mathrm{LZ} = 0$. With endless time the electrons always settle, and this is the old rule of @sec:ret-old-rule.

*Steep lines.* A large difference of slopes means that the lines are near to each other for a short way only. That works like speed.

*What stands on top?* The time that the molecule spends in the gap is about $2H_{12}/(v\,|s_1 - s_2|)$. The time that the electrons need is about $\hbar/H_{12}$. Divide one by the other, and apart from a number you have the exponent. *The formula compares two times.*

## Put numbers in {#sec:ret-numbers}

::: example ex:ret-crossing (Five couplings)
*Question.* The slopes differ by 200 kJ/mol for each ångström. The atoms move with 1000 m/s. How large is the chance to keep the character for a coupling of 0.5, 1, 2, 5 and 10 kJ/mol?

*Plan.* First everything for one molecule and in SI units, then the formula.

*Work.* The slopes: $200\,000\ \mathrm{J/mol} / 6.022 \times 10^{23}\ \mathrm{mol^{-1}} / 10^{-10}\ \mathrm{m} = 3.32 \times 10^{-9}$ N.

A coupling of 1 kJ/mol is $1.661 \times 10^{-21}$ J. The exponent is
$$ \frac{2\pi \times (\qty{1.661}{} \times 10^{-21})^2}{\qty{1.055}{} \times 10^{-34} \times 1000 \times \qty{3.32}{} \times 10^{-9}} = \qty{0.0495}{} , $$
and $P_\mathrm{LZ} = \mathrm{e}^{-0.0495} = 0.95$.

The coupling stands in a square. For 2 kJ/mol the exponent is four times as large, for 5 it is 25 times, and so on:

| Coupling $H_{12}$, kJ/mol | 0.5 | 1 | 2 | 5 | 10 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Exponent | 0.012 | 0.049 | 0.198 | 1.24 | 4.95 |
| Chance to keep the character | 0.99 | 0.95 | 0.82 | 0.29 | 0.01 |

: One pass through a crossing, computed from @eq:ret-landau-zener.

*Check.* 1000 m/s is 1 Å in 100 fs. That fits a turn that takes 200 fs.

*What it means.* From 1 to 10 kJ/mol the answer goes from "nearly always" to "nearly never". And 10 kJ/mol is four times $RT$ at room temperature, a small energy in chemistry.
:::

::: figure fig:ret-chance {fig=p9-09-chance-against-coupling width=1}
The chance to keep the character against the coupling, for the numbers of @ex:ret-crossing. Dots: the five couplings of the table. One half is reached at 3.7 kJ/mol. A model.
:::

::: figure fig:ret-faster {fig=p9-09-faster-is-straighter width=1}
The same crossing with a coupling of 5 kJ/mol, at 500, 1000, 2000 and 4000 m/s. The faster the molecule, the more of the stream goes straight on. Of a hundred molecules, the widths show 8, 29, 54 and 73. A model.
:::

## What the formula says about the eye {#sec:ret-formula-eye}

It would be nice to put the 0.65 of the eye into the formula and to read off a coupling. Do not do it! The formula knows one direction and one pass. A touch needs two directions, the hydrogen atoms of the dye move out of the plane, and it can come by a second time. A review of the theory says that the picture with two states and one angle is too small. It asks for at least two coordinates and three states for such a turn [@levine2007].

What stays is the direction of the answer. Speed helps the molecule to go straight on. The group in Berkeley found that the yield of the dye falls a little for light of more than 500 nm. A photon with less energy starts the turn with less speed, and the authors compared their numbers with a formula of this kind. From 500 down to 450 nm the yield stays the same. There, they say, more of the extra energy goes into swings that do not turn the bond [@kim2003]. The effect is small, 5 parts in a hundred. It is what a formula of this kind asks for, and it is no proof that the simple model holds.

And the cousin with its bend at 9-10, with its yield of 0.26? It takes longer to turn, says a calculation. In its excited state there is a small hill on the way. Molecules are held up before it, and many fall to the lower curve before they have turned far. These come back to the old shape. The authors looked at the speed in the funnel as well, and they do not think that it is the main reason [@chung2010]. So here the formula with its one speed would lead us astray. *A photon gives the energy. The shape of the surfaces decides what becomes of it.*

::: check chk:ret-more-coupling (More coupling)
@fig:ret-check-coupling shows two crossings, *A* and *B*, with the same lines and the same speed.

1. Which one has the larger coupling?
2. In which one do more molecules keep their character?
3. In which one do more molecules stay on their curve?
4. The coupling of *A* is doubled. What happens to the exponent?
5. In *B* you want the same chance as in *A*. What would you have to do with the speed?
:::

::: figure fig:ret-check-coupling {fig=p9-09-check-more-coupling width=1}
For @chk:ret-more-coupling. Two crossings with different couplings, a model.
:::
