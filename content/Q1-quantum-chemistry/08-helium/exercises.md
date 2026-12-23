---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. You may use $1\ E_\mathrm{h} = 27.2114$ eV and $1\ a_0 = 52.918$ pm all the time.

## First steps

::: exercise exr:hli-lithium-ion {level=1 kind=computation}
The ion Li⁺ has three protons and two electrons.

- *(a)* Find its energy with the average push, for clouds that do not change.
- *(b)* Find its energy with the best size of the cloud.
- *(c)* The two prices in the table are 75.640 eV and 122.454 eV [@kramida2024]. How much is missing after each step?
:::

::: exercise exr:hli-which-function {level=1 kind=computation}
Four functions were tried for Li⁺. Somebody mixed up the results: $-7.2487$, $-9.0000$, $-7.2682$ and $-7.2227$ hartree. The functions were:

- **P:** no push at all, and the solution of what is left;
- **Q:** one cloud with the best size;
- **R:** two sizes, written both ways;
- **S:** one size and one term with $r_{12}$.

- *(a)* Which number belongs to which function?
- *(b)* Which of the steps is "in and out"? Does the same step win more or less here than in helium (@fig:hli-what-each-step-wins)?
- *(c)* The measured energy is $-198.094$ eV. Which of the four numbers are not allowed to be compared by the rule "lower is better"?
:::

::: exercise exr:hli-first-price {level=1 kind=computation}
*Before you compute.* An ion has seven protons and two electrons. Is the price of its first electron nearer to 100, to 500 or to 1000 eV? Write down how you guessed.

- *(a)* Compute the price with @eq:hli-row.
- *(b)* What does the second electron cost?
- *(c)* Why is the first one cheaper, although both come out of the same cloud?
:::

::: exercise exr:hli-third-electron {level=1 kind=computation}
The third electron of lithium moves mostly outside of a cloud with two electrons (@fig:hli-problem-three-electrons).

- *(a)* Each of the two inner electrons has $\zeta = 2.69$. Which share of one inner cloud lies within 1 bohr? Use @eq:hli-cloud-charge.
- *(b)* Which charge pushes and pulls in sum on the third electron at 1 bohr, and which one far outside?
- *(c)* The price of the third electron is 5.392 eV [@kramida2024]. As for helium in @sec:hli-not-the-nucleus, but with $n = 2$: which charge has a one-electron atom with this price?
- *(d)* What does this number *not* say?
:::

::: figure fig:hli-problem-three-electrons {fig=q1-08-problem-three-electrons width=0.9}
For @exr:hli-third-electron. The charge that acts on the third electron of lithium at the distance $r$: three protons minus the part of the inner cloud that is nearer to the nucleus. Computed.
:::

## Two ideas at once

::: exercise exr:hli-many-in-one-cloud {level=2 kind=derivation}
Chapter 6 asks what would happen if any number of electrons could sit in 1s. Let $N$ electrons share one function $\mathrm{e}^{-\zeta r}$ around the charge $Z$.

- *(a)* How many pairs of electrons are there?
- *(b)* Write the three bills for $N$ electrons.
- *(c)* Show that the best size is $\zeta = Z - \tfrac5{16}(N - 1)$ and that the energy is $-\tfrac N2\zeta^2$.
- *(d)* For which $N$ would $\zeta$ be zero? Can this happen in a neutral atom, with $N = Z$?
:::

::: exercise exr:hli-sizes {level=2 kind=computation}
The densest shell of a cloud $\mathrm{e}^{-2\zeta r}$ lies at $1/\zeta$.

- *(a)* Find this distance in pm for H⁻, He, Li⁺ and Be²⁺, with the best single size.
- *(b)* All four have two electrons. By which factor does the size change from H⁻ to Be²⁺?
- *(c)* For one of the four this single size is a bad picture. Which one, and why?
:::

::: exercise exr:hli-virial {level=2 kind=derivation}
At the best size of the cloud the motion of helium has $+2.848$ hartree, and pull and push together have $-5.695$.

- *(a)* What is the ratio of the two numbers?
- *(b)* Show that this is no accident. Let $\zeta$ be a size that stretches the whole function. Then the motion is $A\zeta^2$ and the rest is $-B\zeta$, with any numbers $A$ and $B$. Find the best $\zeta$.
- *(c)* Does the rule also hold for @eq:hli-hylleraas? What must stay fixed there while you turn $\zeta$?
- *(d)* Test it with the real helium in @sec:hli-three-costs.
:::

::: exercise exr:hli-rest-of-row {level=2 kind=data}
Look at @fig:hli-rest-of-the-formula and at the table in @ex:hli-row-of-ions.

- *(a)* Compute the rest in percent of the price for He, C⁴⁺, Ne⁸⁺ and Ca¹⁸⁺. Where is the formula best?
- *(b)* Compare the rest at Ne⁸⁺ and Ca¹⁸⁺ after you take 1.5 eV away. By which factor does it grow when $Z$ doubles? Which power of $Z$ is this?
- *(c)* Estimate the rest for Mg¹⁰⁺ with $Z = 12$, and then the price of its first electron.
:::

::: exercise exr:hli-lithium-minus {level=2 kind=context views=true}
Can a lithium atom hold a fourth electron?

- *(a)* Draw Li⁻ in three views: what you would measure, the clouds, and a line of symbols that says where each electron is.
- *(b)* Two electrons are in a small and tight cloud. Which charge is left for the other two, when they are far outside? Which ion of this chapter do they remind you of?
- *(c)* A lithium atom gives back 0.618 eV when it takes an electron [@pubchem2026]. H⁻ is bound with 0.754 eV. Why is the first number smaller, although the pictures are alike?
- *(d)* Use the same picture for helium. Why does He not take a third electron?
:::

::: exercise exr:hli-hydride-in-salt {level=2 kind=context}
There are salts with the ion H⁻. In a crystal of sodium hydride, NaH, the nuclei of neighbours are 244 pm apart [@cod9008680]. (This is a problem on paper. The salt reacts violently with water, and nobody needs it for a calculation.)

- *(a)* For the free ion the loose cloud has $b = 0.283$. Where is its densest shell, in pm?
- *(b)* The sodium ion takes up about 100 pm of the 244 pm. How much room is left for H⁻?
- *(c)* What did the crystal do to the ion? Which of the three bills went up, and what pays for it?
- *(d)* The free ion loses its electron with 0.754 eV. Which light would that be? Why do you expect that the ion in the salt needs photons of a higher energy?
:::

## An evening's work

::: exercise exr:hli-by-shells {level=3 kind=derivation}
Compute five eighths a second way, with the sentence "the farther one of the two counts".

- *(a)* Why is the average push of two shells with the radii $r_1 < r_2$ equal to $1/r_2$?
- *(b)* Write the average of $1/r_{12}$ as an integral over all pairs with $r_1 < r_2$, and say why you may double it.
- *(c)* Do the inner integral. You have seen the result.
- *(d)* Do the outer one, and find $\tfrac5{16}\zeta$ for one half.
:::

::: exercise exr:hli-critical-charge {level=3 kind=derivation}
Let the nucleus have any charge $Z$, not only whole numbers.

- *(a)* When does one electron leave by itself? Write the condition for the function with one size.
- *(b)* Solve it. Which is the smallest $Z$?
- *(c)* Use @eq:hli-two-knobs with $t = 0.6$ and $Z = 1$. How much below $-0.5$ hartree is the ion?
- *(d)* With the same $t$, try $Z = 0.98$ and $Z = 0.97$. On which side of the border is each of them? Why is the true border lower still?
:::

::: exercise exr:hli-with-the-angle {level=3 kind=computation views=true}
Somebody tries the function
$$ \Phi = \mathrm{e}^{-\zeta(r_1 + r_2)}\,(1 + c\,r_1r_2\cos\theta_{12}), $$
where $\theta_{12}$ is the angle between the two electrons, seen from the nucleus.

- *(a)* Which way of avoiding is this, in and out or left and right? Must $c$ be positive or negative?
- *(b)* Draw the chance of the second electron on a circle around the nucleus, with the first one at 0 degrees. Compare your curve with @fig:hli-dent-around-the-other. What is different near 0 degrees?
- *(c)* The best values give $-2.8625$ hartree for helium. How many eV does this gain over @ex:hli-second-step? How many eV does @eq:hli-split gain? What do the two together leave open?
- *(d)* Say in one sentence each what this function looks like to your eyes, what it says about two electrons, and which symbol carries the news.
:::

::: exercise exr:hli-fit-the-rest {level=3 kind=data}
The rest in @ex:hli-row-of-ions is flat first and then grows. Try $R = u + wZ^4$ with two numbers $u$ and $w$.

- *(a)* Use He and Ca¹⁸⁺ to find $u$ and $w$.
- *(b)* What does your formula say for C⁴⁺, O⁶⁺ and Ne⁸⁺? Compare.
- *(c)* For a fast electron in 1s relativity makes the level lower. The change is about $\tfrac14\alpha^2Z^2$ of its energy $\tfrac12Z^2$ hartree, with $\alpha = \tfrac1{137}$. Turn this into a number $w$, in eV. Is it the same as yours?
- *(d)* Which of the two numbers would you use for an ion with 50 protons? Would you trust the formula there?
:::

::: exercise exr:hli-two-lamps-in-one {level=3 kind=context}
The light of a lamp with helium has two sets of lines (@fig:hli-problem-helium-tunes). The lines of one set never share a level with the lines of the other one.

- *(a)* Lift one electron of helium. Which two kinds of levels are there, by Chapter 6?
- *(b)* The levels 1s2p of the first kind lie 20.964 eV above the lowest state, and 1s3d of this kind 23.074 eV. For the second kind the numbers are 21.218 and 23.074 eV [@kramida2024]. Which two lines come out?
- *(c)* An electron that jumps by light keeps its spin. Use this to explain why there are two sets.
- *(d)* Somebody says that the lamp holds two different gases, one for each set. Which test would decide?
- *(e)* The figure has one line that belongs to neither set, at 469 nm. It comes from He⁺. Which jump is it?
:::

::: figure fig:hli-problem-helium-tunes {fig=q1-08-problem-helium-tunes width=0.97}
For @exr:hli-two-lamps-in-one. Some strong lines of helium in the light that we see, in three rows. Computed from the levels [@kramida2024]. The heights say nothing about how bright a line is.
:::
