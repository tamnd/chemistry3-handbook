---
title: The Bond of Nitrogen
---

In Chapter 3 you measured the length of a molecule from the comb of its turning lines. Nitrogen has no such comb, because a stick without a dipole gives the field nothing to pull at. Raman light has a comb for it.

## A stick that shows its cloud twice {#sec:ram-twice-a-turn}

The cloud of a stick is not equally soft in all directions. Along the bond the electrons follow the field more easily than across it. So when the stick turns in the light, its softness in the direction of the field goes up and down. The dipole that the light makes gets larger and smaller with the turning, and this gives new colours, as in @eq:ram-three-notes.

How often does the softness go up in one full turn?

::: figure fig:ram-two-turns {fig=p5-07-two-turns-of-the-cloud width=1}
One full turn of a stick in a field that points up, drawn by hand. The dots on the curve are the softness in the direction of the field. The stick lies along the field two times in each turn, once with the one end up and once with the other.
:::

Twice. For the softness, a stick with its head up is the same as a stick with its head down. A dipole would feel the difference, a cloud does not. So a molecule that turns $n$ times in a second changes the light by $2n$, and not by $n$.

::: law law:ram-steps-of-two (Steps of two) {evidence=lab:ram-rasetti-1929 lean="none: recalled from F7, the product of two directions"}
When a straight molecule turns in Raman light, its number of the turning changes by
$$ \Delta J = 0, \pm 2. $$ {#eq:ram-steps-of-two}

*Limits:* one photon in and one photon out, and a molecule that turns freely, in a gas. A round molecule such as methane has the same softness in all directions, and its turning shows nothing.

*Evidence:* the teeth of nitrogen and oxygen stand where steps of two put them, and nowhere else.
:::

The levels are the old ones, $\tilde BJ(J+1)$. Take a step of two from the level $J$:
$$ \Delta\tilde\nu = \tilde B(J+2)(J+3) - \tilde BJ(J+1) = \tilde B(4J+6). $$

::: law law:ram-turning-lines (Turning lines in Raman light) {evidence=lab:ram-rasetti-1929 lean="none: a difference of two levels"}
A stiff stick that starts from the level $J$ gives a line at the distance
$$ \Delta\tilde\nu = 4\tilde B\left(J + \tfrac32\right), \quad J = 0, 1, 2, \ldots $$ {#eq:ram-turning-lines}
on both sides of the lamp.

*Limits:* a stiff stick. For high $J$ the bond gets longer, and the lines move together a little.

*Evidence:* the measured teeth of nitrogen lie within about 1 cm⁻¹ of this formula (@lab:ram-rasetti-1929).
:::

::: figure fig:ram-steps-of-two {fig=p5-07-steps-of-two width=1}
The turning levels of nitrogen with the first four steps of two. Below are the four lines that belong to them. The first one stands at $6\tilde B$, and the others follow in steps of $4\tilde B$.
:::

There are two differences to the comb of Chapter 3. There the first tooth stood at $2\tilde B$, and the next ones followed in steps of $2\tilde B$. Here the first one stands at $6\tilde B$, and the steps are $4\tilde B$. So the first gap is larger than the others, by a factor of one and a half. This will be useful.

## The teeth of nitrogen {#sec:ram-teeth-nitrogen}

For his second paper Rasetti used an ultraviolet line of the mercury lamp, since faster light makes a stronger trace. (The warning of @sec:ram-two-days holds here too: such light burns skin and eyes, and nobody repeats this.) His plates are printed in the paper. We let a program measure the print once more. On it one can see only the strong teeth, and the bright lamp covers the first ones.

::: figure fig:ram-teeth-nitrogen {fig=p5-07-teeth-of-nitrogen width=1}
Above: how dark the printed plate of 1929 is on both sides of the lamp, measured by us [@rasetti1929a]. The slow change of the grey is taken off. Below: the lines computed for $\tilde B$ = 1.99 cm⁻¹ at 298 K. Strong and weak teeth take turns, and the strong ones have an even $J$.
:::

The lines of nitrogen take turns: strong, weak, strong, weak. Rasetti saw both kinds. He found that the *strong* ones have an even $J$, and from all of them he got $\tilde B$ = 1.975 ± 0.01 cm⁻¹ [@rasetti1929a].

::: example ex:ram-length-of-nitrogen (A length without a dipole)
How long is the bond of nitrogen, if $\tilde B$ = 1.975 cm⁻¹?

A guess first. In Chapter 3 carbon monoxide had 1.92 cm⁻¹ and a bond of 113 pm. Nitrogen has nearly the same mass, and its $\tilde B$ is a little larger. So its bond is a little shorter.

The sum. The mass of one atom is 14.003 u, so the reduced mass is $m_\mathrm{r}$ = 7.0015 u. The formula of Chapter 3, $\tilde B = h/8\pi^2cm_\mathrm{r}R^2$, becomes with these units
$$ R = \frac{\qty{410.58}{}\ \text{pm}}{\sqrt{m_\mathrm{r}\tilde B}} = \frac{\qty{410.58}{}}{\sqrt{\qty{7.0015}{}\cdot\qty{1.975}{}}} = \qty{110.4}{}\ \text{pm}. $$

*Look back.* The table of today has $\tilde B_0$ = 1.9896 cm⁻¹ for the same state [@huberherzberg2026], and this gives 110.0 pm. The plate of 1929 is wrong by 4 parts in a thousand. And how sure was Rasetti? His ± 0.01 is half a percent, so the length is good to a quarter of a percent, ± 0.3 pm. The true value lies just outside.
:::

So a gas that takes no infrared light has told us its length to one part in 250.

## The teeth that are missing {#sec:ram-teeth-oxygen}

Now oxygen. The same formula, another number. But count the teeth from the lamp, and something is wrong.

::: figure fig:ram-teeth-oxygen {fig=p5-07-teeth-of-oxygen width=1}
Oxygen, drawn in the same way as nitrogen. Above: the measured darkness of the plate of 1929 [@rasetti1929a], here with the depth of the teeth made larger. Below: the lines computed for $\tilde B$ = 1.44 cm⁻¹ at 298 K. All lines with an even $J$ are missing. Short grey marks show where they would stand.
:::

In oxygen every second tooth is *absent*. It is not weak, it is not there. Only odd $J$ exist: 1, 3, 5 and so on. There is no molecule of oxygen (made of two atoms ¹⁶O) that does not turn at all.

Why? The two ends of the molecule are the same kind of nucleus, and nature does not let you mark them. For the nuclei of ¹⁶O, which have no spin, this forbids every second state. For the nuclei of nitrogen, which have a spin, both kinds of states exist, but one kind is twice as crowded. The rule and the count stand in P6 Chapter 6. Here we only need its result: *in nitrogen the even levels are twice as crowded, in oxygen the even levels do not exist.*

But if every second tooth is missing, how does one notice it? The teeth of oxygen stand at equal steps, 11.5 cm⁻¹. If you believe that all teeth are there, you put $4\tilde B$ = 11.5 and get $\tilde B$ = 2.88. Then the bond has 86 pm, and that is wrong. What tells you?

The *first gap*. It is measured from the lamp, and it knows the numbers.

::: example ex:ram-first-line (What the first gap knows)
Where does the first line stand, and how large is this first gap in steps of the comb? Take nitrogen with $\tilde B_0$ = 1.9896 and oxygen with 1.4377 cm⁻¹ [@huberherzberg2026].

A guess first. If all lines are there, the first gap is one and a half steps, 6 to 4.

The sum. Nitrogen has $J$ = 0, so its first line is at $6\tilde B$ = 11.9 cm⁻¹. Its strong lines have $J$ = 0, 2, 4, with steps of $8\tilde B$ = 15.9. Counted in steps of the strong lines, the first gap is 6/8 = 0.75. Oxygen begins with $J$ = 1, and this is $10\tilde B$ = 14.4 cm⁻¹. The steps are $8\tilde B$ = 11.5, so the first gap is 10/8 = 1.25 steps.

*Look back.* Three answers are possible: 1.5 steps when all are there, 0.75 when only even ones are there, and 1.25 when only odd ones are there. You need no scale in cm⁻¹ for this. A ruler on the print is enough. Rasetti decided in just this way that the lines of oxygen are odd: the first distance was 10/8 of the others, and not 6/8 [@rasetti1929a].
:::

::: example ex:ram-length-of-oxygen (The bond of oxygen)
Rasetti found $\tilde B$ = 1.430 cm⁻¹ for oxygen. How long is the bond?

The reduced mass is 15.9949/2 = 7.9975 u. So
$$ R = \frac{\qty{410.58}{}}{\sqrt{\qty{7.9975}{}\cdot\qty{1.430}{}}} = \qty{121.4}{}\ \text{pm}. $$

*Look back.* Today's number for the same state is 121.1 pm. The double bond of oxygen is 11 pm longer than the triple bond of nitrogen, though its atoms are smaller. Two shared pairs pull less than three.
:::

With a wrong count of the teeth, the lines still stand on one straight line. They look perfect. But the straight line does not go through the right point. Hold this for the data lab: a good fit does not prove that the numbers under it are right.

::: figure fig:ram-check-gap {fig=p5-07-check-first-gap width=1}
For the check: computed strong lines of two gases, without a scale. The grey bar is the lamp.
:::

::: check chk:ram-first-gap (Check yourself)
1. One comb in @fig:ram-check-gap belongs to nitrogen (strong lines only) and one to oxygen. Which is which? Use a ruler.
2. A straight molecule with two *different* ends has $\tilde B$ = 2 cm⁻¹. Where are its first two lines in Raman light, and where are its first two lines in the far infrared?
3. Why does methane show no turning lines in Raman light?
:::
