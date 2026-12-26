---
title: They avoid each other
---

We have turned the only knob that there was, and 1.52 eV are still missing. Chapter 7 says what this means. The family is too small. No size of the cloud will do. So which idea is missing in the function?

## What a product cannot say {#sec:hli-correlation}

Look at $\Phi = \mathrm{e}^{-\zeta r_1}\mathrm{e}^{-\zeta r_2}$ again. It is a product. Say you find electron 1 to the left of the nucleus, 30 pm away. Where will you find electron 2? The function answers: as often on the left as on the right. It feels only the average cloud of its partner, and not the partner.

In a real atom two charges push each other in each moment, and so they keep out of each other's way.

::: definition def:hli-correlation (Correlation) {lean="none: a name for a comparison"}
Two electrons are *correlated* when the chance of finding one of them at a place depends on where the other one is found in the same look. A single product of two orbitals with a singlet of spins has no such dependence. The energy that the best such product misses is the energy of correlation.
:::

How much is it for helium? There is a product that is better than ours, because a cloud can have a better form than $\mathrm{e}^{-\zeta r}$. The best form of all gives $-2.8617$ hartree (we computed it with many functions, and Chapter 13 shows the way). The complete solution has $-2.9037$. So of our 1.52 eV about 0.38 eV are due to the poor form of the cloud, and 1.14 eV are correlation.

That is 1.4 percent of the energy of the atom. Do not throw it away. It is a quarter of the energy of a strong bond, and bonds are made of differences of this size.

Electrons can avoid each other in two ways (@fig:hli-in-and-out and @fig:hli-left-and-right). When one is near the nucleus, the other one can be farther out: *in and out*. Or both are equally far out and stay on different sides: *left and right*. We take them one after the other.

## In and out {#sec:hli-in-and-out}

Give the two electrons different sizes. One gets a tight cloud with the size $a$, the other one a loose cloud with the size $b$. But which one gets which? Nobody can tell the two electrons apart (Chapter 6), so the function has to say it both ways:
$$ \Phi = \mathrm{e}^{-ar_1 - br_2} + \mathrm{e}^{-br_1 - ar_2} . $$ {#eq:hli-split}

::: figure fig:hli-in-and-out {fig=q1-08-in-and-out width=0.95}
In and out. One electron in the tight cloud and one in the loose cloud, and the same with the two exchanged. The function is the sum of both. The labels 1 and 2 are only for our eyes.
:::

This is no longer a product. If you find one electron close to the nucleus, the first term is the large one, and it says that the other electron is in the loose cloud.

::: example ex:hli-split (The third step)
The three bills of this function can still be done by hand, with the integrals of @sec:hli-cloud, but they fill a page. We give the result. For helium the best pair is $a = 2.183$ and $b = 1.189$, and
$$ E = -\qty{2.8757}{}\ E_\mathrm{h} = -\qty{78.25}{eV}. $$
Of the 1.52 eV half is found, and 0.75 eV are left.

The two sizes lie far apart, one above the charge of the nucleus and one near 1. Read them with care. It is one state of two electrons, and it is not an inner electron with an outer one.
:::

Split the pair yourself in @fig:hli-split-the-pair. The energy falls at first, whichever way you pull. Too large a split costs again.

::: figure fig:hli-split-the-pair {fig=q1-08-split-the-pair width=0.97 interactive=split-the-pair}
The energy against the split $(a - b)/(a + b)$ of the two sizes, left for helium and right for H⁻. Each split has its best mean size. The dashed line on the right is a hydrogen atom with the second electron far away. On the web page you pull the two sizes apart. Computed.
:::

With any function that depends only on the two distances $r_1$ and $r_2$, however clever, helium stops at $-2.8790$ hartree. That is 0.67 eV above the goal. In and out is less than half of the story.

## The distance itself {#sec:hli-distance}

For left and right the function must know the angle, or better, the distance between the two electrons. Why not put it in?

::: figure fig:hli-left-and-right {fig=q1-08-left-and-right width=0.95}
Left and right. Both electrons are equally far from the nucleus. In a product the two pictures are equally likely. In the atom the right one is about twice as likely.
:::

::: definition def:hli-hylleraas (A function that knows the distance) {lean="none: a family of trial functions"}
A function of the form
$$ \Phi = \mathrm{e}^{-\zeta(r_1 + r_2)}\,(1 + b\,r_{12}) $$ {#eq:hli-hylleraas}
is a *Hylleraas function* with one term. The number $b$ says how fast the function grows when the two electrons go apart. With more terms in the bracket it can come as near to the solution as you like.
:::

::: example ex:hli-with-the-distance (The fourth step)
*Two knobs: the size $\zeta$ and the number $b$.* The best values for helium are $\zeta = 1.850$ and $b = 0.366$, and
$$ E = -\qty{2.8911}{}\ E_\mathrm{h} = -\qty{78.67}{eV}. $$
Only 0.33 eV are left. The first electron costs 24.25 eV, and the table says 24.59 eV.

*Is $b$ large?* Put both electrons 0.593 bohr from the nucleus, where the cloud of @ex:hli-second-step has its hill. If they stand at the same place, then $r_{12} = 0$, and the bracket is 1. If they stand on opposite sides, then $r_{12} = 1.19$, and the bracket is 1.43. The chance goes with the square. So the place beside the first electron has 0.49 of the chance of the place opposite to it.

*Look at $\zeta$, too.* It went up from 1.69 to 1.85. Electrons that avoid each other can both sit closer to the nucleus.
:::

This is the dent that an electron makes in the cloud of the other one (@fig:hli-dent-around-the-other). It is a wide and shallow dent. In no place is the chance zero, not even where the two meet.

::: figure fig:hli-dent-around-the-other {fig=q1-08-dent-around-the-other width=0.9}
The first electron stands at 0 degrees, and the second one walks around the nucleus at the same distance. Flat line: a product. Curve: the function of @ex:hli-with-the-distance. Computed.
:::

::: remark
**Why not a hole down to zero?** Where two electrons touch, their push $1/r_{12}$ has no limit. Yet a function with zero chance there would have to bend sharply, and that costs motion. The exact function makes a trade. It has a finite height at the meeting point and a *kink* there: starting from it, the function grows by the fraction $\tfrac12$ for each bohr of distance. This kink makes the energy of motion fall as fast as the push rises. Our $b = 0.366$ is a compromise for the whole atom. Functions without $r_{12}$ can never make the kink, and so they come near to the goal only slowly. This will cost the computers of Q2 much time.
:::

## With a pencil {#sec:hli-two-knobs}

The paper lab of Chapter 7 can be played again, now with two numbers to turn. The integrals of @eq:hli-hylleraas have been done, and what is left is arithmetic. Choose a number $t$, which is $b/\zeta$. Compute
$$ \begin{aligned} N &= 1 + \tfrac{35}8t + 6t^2, \\ A &= 1 + \tfrac{25}8t + 4t^2, \\ B &= Z\left(2 + \tfrac{15}2t + 9t^2\right) - \left(\tfrac58 + 2t + \tfrac{35}{16}t^2\right). \end{aligned} $$ {#eq:hli-two-knobs}
Then the energy is $E = (A\zeta^2 - B\zeta)/N$, and for each $t$ the best size is $\zeta = B/2A$ with $E = -B^2/(4AN)$. Look for the three costs in it: $A$ is the motion, and $B$ has the pull and the push.

Begin with $t = 0$. You get $N = A = 1$ and $B = 2Z - \tfrac58$, and this is the second step. Now take helium and $t = 0.2$. Then $N = 2.115$, $A = 1.785$ and $B = 6.6075$, so $\zeta = 1.851$ and $E = -2.8911$. Each person in a class takes another $t$. Who gets the lowest energy? Nobody can get below $-2.9037$.

## The ladder {#sec:hli-ladder}

@fig:hli-ladder-of-answers-2 shows how far the first two ideas came, and @fig:hli-ladder-complete has all the steps, much enlarged.

::: figure fig:hli-ladder-of-answers-2 {fig=q1-08-ladder-of-answers-2 width=0.9}
The first three answers and the measured value. Without the push the energy is far too low. From then on each answer is too high, and each is better than the last one.
:::

::: figure fig:hli-ladder-complete {fig=q1-08-ladder-complete width=0.97}
The steps from the average push to the complete solution of @eq:hli-energy, in eV. The measured value lies at the dashed line. Computed, and measured values from the table [@kramida2024].
:::

::: figure fig:hli-what-each-step-wins {fig=q1-08-what-each-step-wins width=1}
Each step in one line: what the function knows, the energy, and what is still missing. All energies are our own calculations.
:::

One line in @fig:hli-what-each-step-wins needs a word. With a third term in the bracket, $c\,(r_1 - r_2)^2$, the function knows both ways of avoiding, and 0.026 eV are left. The complete solution is even 0.009 eV *below* the measured value. That is no error of the principle. @eq:hli-energy leaves out that the nucleus moves a little, and it knows nothing of relativity. For helium that is all that separates it from nature.

## An ion that should not exist {#sec:hli-hydride}

Give a hydrogen atom a second electron. The ion H⁻ has the same formula as helium, only with $Z = 1$. Does it hold together? The test is simple to say: its energy has to be below $-0.5$ hartree. This is what a hydrogen atom has when the second electron is far away.

::: example ex:hli-hydride (Four functions for H⁻)
*One size.* By @eq:hli-best $\zeta = 1 - 0.3125 = 0.6875$ and $E = -0.4727$ hartree. That lies *above* $-0.5$, by 0.74 eV. By this function the ion falls apart.

*Two sizes.* The best pair is $a = 1.039$ and $b = 0.283$, and $E = -0.5133$. This is below, by 0.36 eV. The ion holds.

*One size and the distance.* With $t = 0.6$ in @eq:hli-two-knobs you get $E = -0.5088$. It holds, too, by 0.24 eV.

*Fifty terms.* $E = -0.5277$ hartree, and the second electron is bound with 0.755 eV. The measured value is 0.754 eV [@milosevic2016].
:::

::: figure fig:hli-hydride-on-the-edge {fig=q1-08-hydride-on-the-edge width=0.95}
The ion H⁻ with four functions. The line in the middle is a hydrogen atom with a free electron. Only what lies below it is an ion. Computed.
:::

For helium the correlation was a small correction. For H⁻ it decides about yes and no. The reason is in the sizes. One proton cannot hold two electrons in one tight cloud. In the cloud with one size the pull gives each electron 0.688 hartree. An electron that leaves takes the push with it, 0.430 hartree, so the push eats five eighths of the pull. In helium it eats less than a third. What is left for H⁻, 0.258 hartree, hardly pays for the motion of that electron, 0.236. But the proton can hold one of them tightly, almost as in a hydrogen atom (1.039), and the other one far out and loosely (0.283). The loose one is out there, and it sees an atom that is neutral. What holds it then? Two things. Its cloud reaches into the inner one, and there it feels the pull of the proton. This is enough for the function with two sizes. And the atom leans a little when a charge is near, and the inner cloud makes room on the side where the outer electron is. Chapter 9 computes how soft an atom is.

This ion has one bound state and no other one [@milosevic2016]. A push or a light with a little more than 0.75 eV, and it is a hydrogen atom again.

::: check chk:hli-hydride
1. In @fig:hli-check-hydride four functions A to D were tried for an ion with two electrons. Which of them say that the ion holds?
2. Which kind of avoiding does @eq:hli-split describe, and which kind does it leave out?
3. A product and a function with $r_{12}$ are both normalized. In which of them does a look at electron 1 tell you something about electron 2?
4. A friend adds a fourth term to the function of helium and gets a *higher* energy than before, with all numbers turned to their best values. What do you tell him?
:::

::: figure fig:hli-check-hydride {fig=q1-08-check-hydride width=0.9}
For the first question. The energies of four functions, and the line of the atom that is left when one electron goes away. Invented numbers.
:::
