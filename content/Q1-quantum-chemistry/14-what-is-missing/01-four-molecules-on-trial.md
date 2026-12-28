---
title: Four molecules on trial
---

A method is on trial. It is the best single determinant, the method of Chapter 13. The witnesses are four molecules whose bonds have been measured for a long time. We ask each of them for three things: how strong is your bond, how long is it, and on which side is the minus charge?

## How strong {#sec:mis-how-strong}

::: example ex:mis-four-bonds (Four bonds)
*The question.* How much energy does it take to pull a molecule apart into its two atoms, by one determinant?

*The way.* We compute the energy of the molecule at its measured length, and the energies of the two atoms, all with the set cc-pVTZ. In an atom the orbitals of the two spins may differ, because its lonely electrons need that. The energy of the atoms minus the energy of the molecule is the depth of the valley. For $\ce{N2}$ it is
$$ 2 \times (-\qty{54.4007}{}) - (-\qty{108.9835}{}) = \qty{0.1821}{}\ E_\mathrm{h} = \qty{5.0}{}\ \text{eV} . $$

| Molecule | One determinant | Coupled clusters | Measured |
| --- | --- | --- | --- |
| $\ce{N2}$ | 5.0 eV | 9.4 eV | 9.9 eV |
| $\ce{CO}$ | 7.5 eV | 10.9 eV | 11.2 eV |
| $\ce{HF}$ | 4.2 eV | 5.9 eV | 6.1 eV |
| $\ce{F2}$ | −1.6 eV | 1.5 eV | 1.7 eV |

*Look at the columns.* The first one is much too small everywhere, by 2 to 5 eV. The second one is a better method, with the same functions. It is off by a few tenths of an electronvolt, and most of that is the fault of the set.
:::

*Coupled clusters* is the name of a method that lets pairs of electrons avoid each other. Here it is a witness only. How it works is a subject of Volume Q3. The measured numbers are the depths of the valleys. To get them we took the measured energies of the bonds from tables of heat [@cox1989] and added the smallest vibration, which no molecule can lose [@huberherzberg2026].

::: figure fig:mis-bonds-on-trial {fig=q1-14-bonds-on-trial width=1}
The same four molecules with three bars each: one determinant, coupled clusters, measured. Both calculations have the set cc-pVTZ.
:::

There are two kinds of wrong in @fig:mis-bonds-on-trial. For $\ce{N2}$, $\ce{CO}$ and $\ce{HF}$ the answer is wrong *in size*. There is a bond, and it is too weak. For $\ce{F2}$ the answer is wrong *in kind*. The question was "does it hold together?", and the answer is "no". A small correction can repair a wrong size. For a wrong yes or no it has to be as large as the thing itself.

The molecule $\ce{F2}$ is not a cloud without any valley, by the way. If you pull the nuclei, the energy rises at first, and there is a lowest place at 133 pm. But the whole valley lies above two free atoms. It is like a bowl on a high shelf: a ball stays in it, and yet it is higher than the floor.

## How long {#sec:mis-how-long}

Lengths are a different story. You saw the table in @sec:scf-molecules. All bonds come out too short, by 1 to 3 pm, and that is only one to three percent. $\ce{F2}$ is 8 pm too short. With coupled clusters the lengths are right within one picometre (@fig:mis-lengths-on-trial).

::: figure fig:mis-lengths-on-trial {fig=q1-14-lengths-on-trial width=0.9}
The computed length minus the measured one, for five molecules. One determinant is always on the short side. Coupled clusters in the same set are close to zero.
:::

How can a method be bad for the energy and good for the length? The length is the *place* of the lowest point. To find a place you compare the molecule with itself, a little longer and a little shorter. It has the same pairs of electrons each time. What the method leaves out is nearly the same at both places, and it falls out of the comparison. It does not fall out completely. The longer bond loses a little more, and so the lowest place moves to the short side.

To find the strength you compare the molecule with two atoms. There a pair is broken, and its part of the fault does not fall out.

## On which side {#sec:mis-which-side}

Carbon monoxide has a small surprise. Its dipole is only 0.11 D, or 0.12 D if the nuclei stood still at their best distance. And the minus end is at the *carbon* [@nistwebbookco2026]. Oxygen pulls electrons more strongly, so many people guess the other way. One determinant guesses the other way, too (@fig:mis-small-dipole-wrong-sign).

::: figure fig:mis-small-dipole-wrong-sign {fig=q1-14-small-dipole-wrong-sign width=0.95}
The dipole of $\ce{CO}$ against the distance of the nuclei, by one determinant and by coupled clusters, with the set aug-cc-pVTZ. Above the zero line the minus end is at the carbon. The dot is the measured value at the length of the bond, 0.12 D.
:::

Is that a bad failure? In numbers it is not. The error is about 0.4 D, and for a molecule such as $\ce{HF}$ with 1.8 D nobody would mind it. Here the true value is close to zero, and a small error turns the sign. So the size of the *answer* counts, too. A method with an error of 0.4 D can tell you which end of $\ce{HF}$ is negative. It cannot tell you that for $\ce{CO}$.

::: remark
**A fair trial.** The witnesses speak against the method, and yet nobody throws it out. It gives lengths to a few percent, shapes, clouds and vibrations, and it does so for molecules with hundreds of atoms. Nearly every better method starts from its orbitals. You only have to know which questions it can bear.
:::

::: check chk:mis-trial
1. @fig:mis-check-trial has the bars of three molecules without their names. They are $\ce{H2}$, $\ce{N2}$ and $\ce{F2}$. Which is which?
2. The computed length of a bond is 1 % too short, and its computed strength is 50 % too small. Why are the two so different?
3. A calculation with one determinant gives a dipole of 5.1 D for a molecule. Do you believe the sign? And if it gives 0.2 D?
4. A friend says: "The valley of $\ce{F2}$ exists in the calculation, so the molecule exists in it, too." What is right, and what is wrong?
:::

::: figure fig:mis-check-trial {fig=q1-14-check-trial width=0.85}
For question 1. One determinant and the measurement for three molecules.
:::
