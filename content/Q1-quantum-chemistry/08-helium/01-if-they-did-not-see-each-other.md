---
title: If they did not see each other
---

Take a helium atom apart in your head. There is one nucleus with the charge +2, and there are two electrons (@fig:hli-three-views-helium). Three particles have three distances between them. Two go from the nucleus to an electron, and we call them $r_1$ and $r_2$. The third one goes from one electron to the other, and we call it $r_{12}$ (@fig:hli-three-distances).

::: figure fig:hli-three-views-helium {fig=q1-08-three-views-helium width=1}
Helium in three views. Left, what you see: nothing but a balloon that rises. Middle, one atom with its two electrons, drawn far too large. Right, the energy as a sum with three kinds of terms.
:::

::: figure fig:hli-three-distances {fig=q1-08-three-distances width=0.8}
One nucleus, two electrons and three distances. Dark green lines are pulls, and the orange line is a push. For a pencil the orange line is the whole trouble.
:::

## One line with five terms {#sec:hli-five-terms}

Before we write the energy, we choose units that do not get in the way. Chapter 5 has them. Energies are in hartree, and lengths are in bohr:
$$ 1\ E_\mathrm{h} = \qty{27.2114}{eV}, \qquad 1\ a_0 = \qty{52.918}{pm}. $$
In these units the electron in hydrogen has $-\tfrac12$. Two charges of one electron each, at a distance of one bohr, push each other with one hartree.

Now read the operator of the energy, term by term. For a nucleus with $Z$ protons and two electrons it is
$$ \hat H = \underbrace{-\tfrac12\nabla_1^2 - \tfrac12\nabla_2^2}_{\text{motion}} \; \underbrace{- \frac{Z}{r_1} - \frac{Z}{r_2}}_{\text{pull}} \; \underbrace{+ \frac{1}{r_{12}}}_{\text{push}} . $$ {#eq:hli-energy}

The sign $\nabla_1^2$ is short for the three second derivatives in the three directions of electron 1. It is the bend of Chapter 2, now in space. So there are two energies of motion, two pulls and one push. (The nucleus is about 7300 times as heavy as an electron, and we let it stand still.)

The wave function $\Psi$ belongs to both electrons together. It needs six numbers: three for the place of electron 1 and three for the place of electron 2. It does not say where each electron is. It says how large the chance is to find one *here* and the other *there* in the same look.

## Without the push {#sec:hli-without-the-push}

Cross out the last term of @eq:hli-energy. What is left is a sum of two parts, and each part speaks of one electron only:
$$ \hat H = \hat h_1 + \hat h_2, \qquad \hat h = -\tfrac12\nabla^2 - \frac Zr . $$ {#eq:hli-parts}

For such a sum there is a trick. Try a *product* of two functions, one for each electron, $\Psi = \psi(1)\,\psi(2)$. The operator $\hat h_1$ works on the first factor and lets the second one stand. If $\hat h\psi = \varepsilon\psi$, then
$$ (\hat h_1 + \hat h_2)\,\psi(1)\psi(2) = \varepsilon\,\psi(1)\psi(2) + \psi(1)\,\varepsilon\,\psi(2) = 2\varepsilon\,\psi(1)\psi(2). $$
Energies add, and chances multiply. That is how two things behave that know nothing of each other, like two dice.

And we know the answer for one electron at a nucleus with the charge $Z$. It is a hydrogen atom that was squeezed: $\psi = \mathrm{e}^{-Zr}$ and $\varepsilon = -\tfrac12Z^2$. So helium without the push has the energy
$$ E = 2 \times \left(-\tfrac12 \times 2^2\right) = -4\ E_\mathrm{h} = -\qty{108.85}{eV}. $$

What does nature say? Pull off the first electron, and it costs 24.587 eV. Pull off the second one from the ion that is left, and it costs 54.418 eV [@kramida2024]. So the two electrons together are bound with
$$ \qty{24.587}{eV} + \qty{54.418}{eV} = \qty{79.005}{eV}, $$
and the measured energy of the atom is $-79.005$ eV, or $-2.9034$ hartree. The zero of the scale is a bare nucleus with both electrons far away.

Look at your prediction. The result is too *low*, by 29.84 eV. That is 38 %, more than a third (@fig:hli-ladder-of-answers-1).

::: figure fig:hli-ladder-of-answers-1 {fig=q1-08-ladder-of-answers-1 width=0.85}
The first answer and the measured one. Without the push helium would be bound by 30 eV too much. The dashed lines are the two prices from the table [@kramida2024].
:::

The direction is no surprise. A push costs energy, and we left the bill out. But was there not a law that says a computed energy is never too low? There was, in Chapter 7. It speaks of a guess for $\Psi$ and the *whole* operator $\hat H$. Here we did the opposite. We solved a wrong operator without an error, and about that the law says nothing.

## What the push does to the others {#sec:hli-three-costs}

You could think that the push costs those 30 eV. It does not. @fig:hli-two-pulls-one-push has the three parts of the energy, once without the push and once for the real atom. We computed the real one with a function of 50 terms, the kind that comes in @sec:hli-distance.

::: figure fig:hli-two-pulls-one-push {fig=q1-08-two-pulls-one-push width=0.95}
Motion, pull, push and their sum, in hartree. Left without the push, right for helium as it is. The push itself is the shortest bar. Computed.
:::

| In hartree | Motion | Pull | Push | Sum |
| --- | ---: | ---: | ---: | ---: |
| Without the push | 4.000 | −8.000 | 0 | −4.000 |
| Real helium | 2.904 | −6.753 | 0.946 | −2.904 |

The push is 0.946 hartree, or 25.7 eV. That is less than the 1.096 hartree by which the energy rose. The electrons moved *outward* when the push came in. The pull got weaker by 1.25, and the motion got cheaper by 1.10. So the push changed the cloud, and the cloud changed the other two costs. We will follow this in two steps: first the push with an unchanged cloud, and then the change of the cloud.

## Why it does not part {#sec:hli-does-not-part}

Now put the last term back, and try the trick again. The term $1/r_{12}$ contains both places. For electron 1 the push at a certain place depends on where electron 2 is *at that moment*. No factor $\psi(1)$ can know this, because it has only the place of electron 1 in it (@fig:hli-why-it-does-not-part).

::: figure fig:hli-why-it-does-not-part {fig=q1-08-why-it-does-not-part width=0.95}
Left, a sum with two terms, each with one place in it: cut it, and you have two problems for one electron. Right, the third term holds on to both places. There is no cut that leaves it whole.
:::

Say it with chances. If $\Psi$ were a product, then a look at electron 1 would tell you nothing about electron 2. But two charges of the same sign do tell something about each other. Where one is, the other one is a little less often.

::: remark
**Could another choice of places help?** Sometimes it does. Hydrogen, too, has two bodies, a proton and an electron. There you take the centre of mass and the one distance between them, and two bodies become one. The three bodies of helium have three distances, and any choice that frees one of them ties up the others. No choice is known that frees all three.
:::

"No formula" does not mean "no solution". The equation has an exact lowest energy, and you can compute it as sharply as you like. Our 50 terms give $-2.903724$ hartree, and more terms change only the digits behind it. What is missing is a short way, one line that you can write on a page. So the rest of the chapter does not look for the line. It asks a better question: how near do you get with one idea, with two, and with three?

::: check chk:hli-parting
1. Which of the three problems in @fig:hli-check-parting falls apart into two easy ones as it stands? Which one does so after a clever choice of the two places?
2. Leave the push out for Li⁺, which has a nucleus with three protons and two electrons. What is its energy in hartree?
3. A friend says: "Helium without the push has $-108.85$ eV, that is lower than the real value, so the principle of Chapter 7 is wrong." What did he miss?
4. In @fig:hli-two-pulls-one-push the motion got *cheaper* when the push came in. What does this say about the size of the cloud?
:::

::: figure fig:hli-check-parting {fig=q1-08-check-parting width=0.97}
For the first question. A: two balls, each on a spring of its own. B: the same two balls with a third spring between them. C: one ball that is held by one spring to the left and by another one to the back.
:::
