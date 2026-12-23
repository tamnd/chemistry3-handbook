---
title: The Charge Stays on One Side
---

Start with the smallest vase that can teach us something. Bromoethane is $\ce{CH3-CH2-Br}$. It has three kinds of bonds, and one of them is weak, the one to bromine. (The liquid catches fire easily, it is harmful to breathe and to swallow, and it is suspected of causing cancer [@pubchem2026]. We only read its file.)

## One bond, two ways to break {#sec:frg-two-ways}

In the spectrometer an electron with much energy flies past the molecule and knocks one of its electrons out. What is left is the molecular ion, $\ce{C2H5Br}$ with one plus charge and one electron without a partner. Now the bond to bromine breaks. There are two pieces, $\ce{C2H5}$ and $\ce{Br}$. And there is *one* plus charge. Who gets it?

::: figure fig:frg-which-side {fig=a2-04-which-side-keeps-the-charge width=1}
One break, two ways. Above, the electron that is left in the bond goes to bromine, and the ethyl group is the ion. Below, it goes to carbon, and bromine is the ion. The heights at the right are measured. Record: Empa in MassBank, by Begley, Constantin, Guillevic, Schlauri, Schneider and Reimann, CC BY.
:::

Follow the electrons in @fig:frg-which-side. A bond has two of them. One was knocked out, so one is left in our picture. When the bond breaks, this last electron goes to one side. The side that gets it is neutral. It is a radical, with one single electron. The side that gets nothing is a cation.

So one break has two possible results:

- $\ce{C2H5+}$ and a bromine atom. The spectrometer sees a peak at 29.
- $\ce{Br+}$ and an ethyl radical. The spectrometer sees two peaks at 79 and 81, one for each isotope.

::: definition def:frg-fragment-ion (Fragment ion) {lean="none: a definition, with nothing to prove"}
A **fragment ion** is an ion that forms when a larger ion breaks inside the mass spectrometer. The other piece of the break has no charge.
:::

Both ways happen. In the measured spectrum 29 has the height 72, and 79 and 81 have 10 each [@empaei2025]. The ethyl group gets the charge more often. We will see in a moment why.

First a warning. *In one molecule only one of the two happens.* A single molecule gives $\ce{C2H5+}$ or $\ce{Br+}$, never both, because it has one charge to give. The spectrum shows both peaks, because it counts many thousand molecules. This is the shelf of vases again. Each vase broke once.

## The piece that nobody weighs {#sec:frg-unseen}

What happens to the bromine atom when $\ce{C2H5+}$ flies off to the detector?

::: figure fig:frg-unseen {fig=a2-04-seen-and-unseen width=1}
The way of the two pieces. The ion feels the electric field and is pulled to the detector. The neutral piece feels nothing. It flies about until the pump takes it away. The box is not to scale.
:::

It leaves no mark at all (@fig:frg-unseen). The field in the instrument pulls at charges, and the bromine atom has none. Sooner or later it finds the opening of the pump.

But you can still find out what it was. No atom is lost in a break. So the mass of the ion before it is the mass of the ion after it, plus the mass of the piece that left. Two of the three you can read, and the third is a subtraction. In bromoethane $108 - 29 = 79$. The unseen piece was bromine. Section 4.2 is made of this subtraction.

Look at toluene in three ways, to keep the peak, the ion and the sum apart (@fig:frg-toluene-views).

::: figure fig:frg-toluene-views {fig=a2-04-three-views-toluene width=1}
Toluene, three views. You see two tall sticks. In the instrument an ion loses a hydrogen atom, and the charge stays on the large piece. You write a sum of masses, and in it stands the hydrogen atom that no stick shows. The two masses are measured. Record: Empa in MassBank, by Begley and others, CC BY.
:::

## The easier one keeps the charge {#sec:frg-easier}

Why does the ethyl group get the charge more often than bromine?

Compare what the charge costs. To pull an electron from a free ethyl radical takes 8.12 eV. To pull one from a bromine atom takes 11.81 eV [@linstrom2026]. All the rest is the same in both ways: the same ion at the beginning, the same bond broken, the same atoms at the end. So the way to $\ce{C2H5+}$ is cheaper by the difference, 3.69 eV or 356 kJ/mol. That is about the energy of a whole bond.

| Piece | Energy to make its ion, eV | Mass of the ion |
| --- | --- | --- |
| $\ce{H}$ | 13.60 | 1 |
| $\ce{Br}$ | 11.81 | 79, 81 |
| $\ce{CH3}$ | 9.84 | 15 |
| $\ce{C6H5}$, ring of benzene | 8.32 | 77 |
| $\ce{CHO}$ | 8.12 | 29 |
| $\ce{C2H5}$ | 8.12 | 29 |
| $\ce{(CH3)2CH}$ | 7.37 | 43 |
| $\ce{C6H5CH2}$, benzyl | 7.24 | 91 |
| $\ce{CH3CO}$ | 7.0 | 43 |
| $\ce{(CH3)3C}$ | 6.70 | 57 |

The table is from the collection of NIST [@linstrom2026]. It has the order that you know from O1 Chapter 7. More carbon neighbours at the charge make it cheaper, and so does a ring of benzene beside it. There is one newcomer. In $\ce{CH3CO+}$ the oxygen atom shares a pair of electrons with the carbon atom that has the charge, and this makes the ion cheap as well.

::: law law:frg-stevenson (The rule of Stevenson) {evidence=lab:frg-alkanes lean="none: a rule from experience, not a theorem"}
When one bond of an ion breaks, both pieces can keep the charge. The piece that takes less energy to turn into an ion keeps it more often.
:::

You find the rule under this name in many books [@dunnivant2008]. Read it with two brakes.

It says *more often*, and not *always*. The peaks 79 and 81 of bromoethane are small, but they are there. An ion that got much energy from the electron can pay for the expensive way too.

And it compares the two sides of *one* break. It does not tell you which of the bonds breaks. For that you need the next step.

## How much does a break cost? {#sec:frg-energy}

A bond between two carbon atoms is strong. In propane it takes 372 kJ/mol to break it [@blanksby2003]. How can molecules of hexane break in such numbers while they fly through an empty box?

::: figure fig:frg-ionise-then-break {fig=a2-04-ionise-then-break width=1}
Hexane, in two steps. The first step is large, 10.13 eV for the electron. From there the way to $\ce{C4H9+}$ is short. The bond that is so strong in the molecule is weak in the ion. Numbers: [@linstrom2026].
:::

Look at the two steps in @fig:frg-ionise-then-break. It takes 10.13 eV to pull an electron out of hexane. At 11.03 eV the first ions $\ce{C4H9+}$ appear [@linstrom2026]. So the *ion* of hexane needs only 0.90 eV more to break, which is 87 kJ/mol. This is a quarter of the price in the molecule.

The reason is the missing electron. It came out of the electrons that hold the chain together, so the bonds of the ion have less glue. And one of the two pieces is a cation with several carbon atoms, on which a charge is not expensive.

The electrons of the instrument have 70 eV. They do not hand all of it over. A fast electron knocks one out and flies on, and the ion is left with some extra energy. How much it is differs from ion to ion. An ion with little of it stays whole and arrives at 86. An ion with more breaks. And when a piece has some energy left, it may break again. Most of this is over before the ions leave the place where they were made [@dunnivant2008].

::: remark rem:frg-two-instruments (Two instruments, two spectra)
This also says why the spectra of two instruments differ a little. Another temperature and another way to the detector give the ions a little more or less to break with. Compare which peaks there are and which are tall, and do not trust the last digit of a height.
:::

So we expect the tall peaks where a break is *cheap*. Either the bond is weak, as the one to bromine, or the ion that forms is a comfortable place for a charge. Nearly everything in this chapter comes from this one sentence.

::: check chk:frg-which-ion
@fig:frg-check-which-ion has two breaks of ethanal (acetaldehyde), $\ce{CH3-CHO}$.

1. Which ions can form, and at which whole numbers would you find them?
2. For each break, which of the two do you expect to be taller? Use the table.
3. The record that we use begins at mass 19. Which of your ions can you not see in it?
4. The record has 29.0032 (100), 44.0262 (95) and 43.0185 (52). Which ion is which?
:::

::: figure fig:frg-check-which-ion {fig=a2-04-check-which-ion width=1}
For @chk:frg-which-ion. Two cuts and four pieces. Fill in the circles.
:::
