---
title: Hydrogen iodide again
---

You know this gas. In Chapter 7 a few lines of light gave the balance of $\ce{H2 + I2 <=> 2HI}$ (@ex:keq-hydrogen-iodide). In P4 its two constants met at the balance (@lab:ste-the-iodide-of-1899). Now take the way apart, $\ce{2HI -> H2 + I2}$, and ask the count what the top is like.

## The hill from nine constants {#sec:top-hill-from-nine}

::: example ex:top-hydrogen-iodide (What 1899 says about the top)
*The unit.* Bodenstein counts how fast HI is lost, and one turn of the equation uses two. So we take half of his constants, and turn his units into L/(mol s). At 700 K this gives $k_\mathrm{r} = 5.79\times10^{-4}$ L/(mol s).

*The line.* The nine points of $\ln k_\mathrm{r}$ against $1/T$ give the slope 185.7 kJ/mol, with a standard error of 1.8. The factor before the exponential is $A = 4.4\times10^{10}$ L/(mol s). The error of $\ln A$ is 0.33, so $A$ is good to a factor of 1.4.

*The balls.* How large is this factor if every touch is as good as any other? We choose $d = 0.35$ nm for two molecules of HI. This is a guess from the sizes of atoms, and no measurement. At 700 K @eq:top-hard-balls gives $1.12\times10^{11}$ L/(mol s) for the mass $\mu = 63.96$ u.

*Two corrections.* The two partners are alike. So the pair looks the same after half a turn, its symmetry number is 2, and the count is halved. (In the old picture one says: do not count each pair twice.) And the slope of a line holds half an $RT$ more than the hill, so $A$ is larger by $\mathrm{e}^{1/2} = 1.65$ (@der:hit-slope-of-the-model). Together the balls have

$$ A_\text{balls} = \tfrac12\times\mathrm{e}^{1/2}\times\qty{1.116e11}{L/(mol.s)} = \qty{9.2e10}{L/(mol.s)}. $$

*The ratio.* $4.4/9.2 = 0.48$.

*Look back.* So about every second touch with enough energy is of the right kind. With $d = 0.30$ nm the ratio is 0.65, and with 0.40 nm it is 0.37. "About one half" is all that one may say.
:::

::: figure fig:top-hill-from-bodenstein {fig=p6-14-hill-from-bodenstein width=1}
The nine constants again, now with $1/T$ to the right. The slope of the line is the hill, 185.7 kJ/mol. The dashed line is the count for balls of 0.35 nm with the same slope. The gap between the two lines is a factor of two. Filled dots: measured [@bodenstein1899].
:::

::: figure fig:top-half-of-touches {fig=p6-14-half-of-the-touches width=1}
Pairs of HI that touch in all ways. If the count of balls were the whole truth, all of them would do. The measured factor says that about one half would be enough. A drawing.
:::

One half is a *large* number. To see this, you must know what a top usually costs.

## What a lost turn costs {#sec:top-lost-turn}

A molecule of HI turns before the touch. It has two directions to turn, and 76 open states at 700 K. A ball has none of this, and so the balls did not lose it. But suppose that the two molecules must lie side by side at the top, in one fixed way. Then the turning is lost. It has become a stiff shaking, back and forth about the right place (@fig:top-tight-loose).

::: figure fig:top-tight-loose {fig=p6-14-tight-top-loose-top width=1}
Two tops of the same height. Left, tight: the partners must stand in one way, and only a few states are open. Right, loose: one partner still turns, and many states are open. A drawing.
:::

::: example ex:top-tight-and-loose (The price of one lost turn)
How many states does *one* direction of turning of HI bring at 700 K, and how many does the shaking bring that takes its place? Let the shaking have 500 cm⁻¹, an invented stiffness.

*Turning.* The two directions have $q = T/\theta_\mathrm{r} = 700/9.247 = 75.7$ together. One direction brings the root, 8.7.

*Shaking.* One step is $500\times1.4388 = 719$ K. The sum is $1/(1 - \mathrm{e}^{-719/700}) = 1.56$.

*The price.* $8.7/1.56 = 5.6$. The top has 5.6 times fewer states, and the reaction is 5.6 times slower, with the same hill.

*Look back.* With 300 cm⁻¹ the price is 4.0, and with 2000 cm⁻¹ it is 8.5. More than 8.7 it can never be. A shake has at least one open state.
:::

Here is the answer to your guess from the start of the chapter. The reaction with the one exact way is slower. You see it in the *share*, and not in the hill or in $kT/h$.

How many turns can two partners lose? Count them. A single atom has no turning, a molecule in a line has two, and a bent one has three. When they touch as balls, two new turns appear, those of the pair. The balls have counted these two already. A stiff bent top has three turns, one more than the pair of balls. This one makes up for one turn of the partners, and all their other turns are lost (@fig:top-lost-motions). So a bent top loses one turn less than the partners had. A stiff top in one line has two turns and makes up for none. An atom and a molecule in a line, such as H and $\ce{H2}$, lose one turn at a bent top and two at a top in a line.

| Partners | Turns before | Turns lost at a stiff top |
| --- | ---: | ---: |
| atom + atom | 0 | 0 |
| atom + bent molecule | 3 | 2 |
| line + line | 4 | 3 |
| line + bent molecule | 5 | 4 |
| bent + bent | 6 | 5 |

::: figure fig:top-lost-motions {fig=p6-14-what-each-lost-motion-costs width=1}
From turning to shaking. For five kinds of partners: how many turns there are before, how many stay at a stiff top, and what the loss costs if each lost turn takes a factor between 3 and 18.
:::

## Eight reactions {#sec:top-eight-reactions}

Is this true? P4 had seven reactions of small gases of the air, with factors $A$ from an evaluation of all measurements [@atkinson2004] (@fig:hit-bars). @fig:top-factors puts them on a new axis: the number of turns that a stiff top would cost. Each factor is divided by that of balls, with the area of 0.35 nm² of P4 for all seven.

::: figure fig:top-factors {fig=p6-14-a-factor-of-eight-reactions width=1}
Measured factors divided by the factor of balls, against the number of turns that are lost at a stiff top. Filled dots: seven reactions of the air [@atkinson2004] and 2 HI [@bodenstein1899]. The band has a factor between 3 and 18 for each lost turn.
:::

All seven lie far below the balls. The loss for one turn is between 3.5 and 18. This is what the table says for turns that become shakes. So the "steric factor" of P4 has an inside now: *it counts states that the top does not have*.

Do not ask too much of it. The errors are large, a factor of two in most $A$. Some tops are not stiff, and some have more than one place for the touch. The number of lost turns puts the points in the right region. It does not predict a single one.

And hydrogen iodide? A stiff top of four atoms would lose three turns. With 5.6 for each, the factor would be about 170 times smaller than for balls. Measured is a factor of two. So the top of this reaction *cannot* be stiff. The partners, or pieces of them, still turn nearly as they like when they cross the line.

## What the ratio says, and what not {#sec:top-ratio-says}

P4 told the end of this story (@sec:hit-hi). In 1967 John Sullivan reported that $\ce{H2}$ and $\ce{I2}$ do not react as two whole molecules [@sullivan1967]. The way goes over two single atoms of iodine and a molecule of hydrogen.

Now remember @sec:top-way-back: forward and back use the *same* line. If HI is made from $\ce{H2}$ and two iodine atoms, then 2 HI fall apart into $\ce{H2}$ and two iodine atoms. At such a top the iodine atoms are nearly free, and that is a loose top. The large factor of 1899 fits this story.

Does it prove the story? No. We chose $d$ ourselves. The factor $A$ stands at the far end of a long line. And a number that fits has misled people about this same reaction before. Take the smaller and safer sentence: *a factor of one half excludes a stiff top*. For that conclusion the errors do not matter, because it has a factor of 80 to spare.

::: check chk:top-read-the-top
@fig:top-read-the-top shows the lines of three reactions with the same slope. The dashed line is the count for balls. *(a)* Which reaction has the tightest top? *(b)* One of the three lies above the balls. Can shape explain that? *(c)* Which of the three has the highest hill?
:::

::: figure fig:top-read-the-top {fig=p6-14-check-read-the-top width=1}
For the check question. Three invented reactions, X, Y and Z, and the count for balls.
:::

You can now read a factor $A$ as a count of states. But @law:top-rate had two conditions, and we have used them without a look. Now look.
