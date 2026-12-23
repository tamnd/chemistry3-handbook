---
title: How the Eye Holds Its Dye
---

Back to the star. The molecule that catches its light is retinal, an aldehyde with 20 carbon atoms. The body makes it from vitamin A, and it can make vitamin A from the orange dye of carrots [@wikipediaretinal2026]. This is no advice to swallow anything: too much ready-made vitamin A is harmful, above all in pregnancy and for children [@wikipediahypervitaminosisa2026].

::: figure fig:imi-bent-straight {fig=o2-03-retinal-bent-and-straight width=1}
Retinal in its two forms. On the left the double bond between carbon atoms 11 and 12 is *cis*, and the chain has a bend. On the right it is *trans*, and the chain is stretched. The other atoms are the same.
:::

Look at the end of the chain in @fig:imi-bent-straight. There is a C=O. The protein around it is called opsin, and its chain has many amino acids. One of them, number 296 in cattle, is a lysine [@andruniow2004]. The side chain of lysine is four carbon atoms with an $\ce{NH2}$ at the end. A primary amine, near an aldehyde: you can say what comes. Retinal and lysine make an imine, and this is the bond of the opening figure. The protein with its dye is called rhodopsin.

::: figure fig:imi-pocket {fig=o2-03-retinal-on-lysine width=1 interactive=retinal-on-lysine}
Retinal in the pocket of rhodopsin from cattle, from a crystal [@pdb1u19]. The C=N to lysine 296 is in colour. The dashed line goes to an oxygen atom of glutamate 113, and it is 3.5 Å long.
:::

::: example ex:imi-lysine
**Is the lysine free?** *The side chain of lysine in water is an ammonium ion with a number near 10.5. Which part has a free pair at pH 7.4?*

*Solution.* By @eq:imi-free, $f = 1/(1 + 10^{10.5 - 7.4}) = 1/(1 + 10^{3.1}) = 7.9 \times 10^{-4}$, so 0.08 %. That is one lysine in 1,300.

*Check.* The pH is three units below the number, so one in a thousand is what you expect.

*What it means.* In water the lysine would be a slow partner. But this lysine is not in water. Inside a protein a charge without a partner is costly, and the number can move by several units. So you may not carry the 10.5 into the pocket. Nobody should say "0.08 %" about opsin.
:::

## One proton moves the colour {#sec:imi-colour}

A chain of double bonds takes up light, and a longer chain takes up light with longer waves (@sec:cjg-longer). Retinal has six double bonds in a row, with the C=O. Its solution, and the imine without a proton, take up light near 380 nm. This is at the edge between the violet and the ultraviolet.

Now put a proton on the nitrogen atom of the imine. The band moves to 440 nm. Put this ion into the pocket of opsin, and the band moves again, to 498 nm in cattle [@hong2023; @andruniow2004].

::: figure fig:imi-three-waves {fig=o2-03-three-wavelengths width=1}
Three places where the same chain takes up light. Only the position of each top is measured. The width of the bands is drawn by hand, and it is the same for all.
:::

Why does a proton do this? The nitrogen atom with a plus sign pulls at the pairs of the whole chain. They spread more evenly over it, so that single and double bonds become more alike. Then the step up in energy becomes smaller. You see how large the change is when you turn the wavelengths into energies.

::: example ex:imi-light
**Three energies.** *How much energy has one mole of particles of light at 380, 440 and 498 nm?*

*Solution.* One particle has $E = hc/\lambda$, and a mole has $N_\mathrm{A}$ times as much. The three constants together make $N_\mathrm{A} h c = \qty{0.119627}{J m/mol}$. Divided by the wavelength in metres:

- 380 nm: $0.119627/(380 \times 10^{-9}) = \qty{315}{kJ/mol}$;
- 440 nm: 272 kJ/mol;
- 498 nm: 240 kJ/mol.

The proton is worth 43 kJ/mol, and the pocket of the protein another 32 kJ/mol. The two differences stand as brackets in @fig:imi-less-energy.

*Check.* The energy must fall as the wavelength grows, by the same factor. $498/380 = 1.31$, and $315/240 = 1.31$.
:::

::: figure fig:imi-less-energy {fig=o2-03-less-energy-longer-wave width=1}
The same three as steps of energy. A shorter arrow is a longer wave. The two brackets show what the proton does and what the pocket does.
:::

The protein does not only hold the dye. It chooses the colour. In your own eye there are three more pigments for colours, and their tops lie at about 420, 530 and 560 nm. All of them have 11-*cis*-retinal on a lysine [@hong2023]. The molecule is the same in all of them, and only the pocket is different.

::: example ex:imi-keeps-the-proton
**Who keeps the proton in place?** *In solution the ion of the imine is an acid, and a base takes its proton. In rhodopsin the proton stays. Look at @fig:imi-pocket and find a reason.*

*Solution.* Beside the nitrogen atom, 3.5 Å away, there is an oxygen atom of glutamate 113. Its acid group has lost its proton and carries a minus sign. A plus and a minus so close together hold each other. To take the proton away means to leave the minus sign without its partner.

*Check.* There is an experiment for it. When the glutamate was exchanged for a glutamine, which has no charge, much of the pigment lost the proton at once. Its band moved to 380 nm, and now it depended on the pH [@sakmar1989]. In rhodopsin itself the number of this proton is above 16, or the water cannot reach it at all [@steinberg1993].
:::

## What the light does {#sec:imi-turn}

A C=C does not turn in the dark (@sec:eli-e-or-z). In ethene the hill for a turn is 272 kJ/mol high (@fig:alk-why-flat). A particle of light at 498 nm brings 240 kJ/mol, and it does not climb this hill. It lifts the whole row of double bonds into a state with more energy. In this state one of the pairs between atoms 11 and 12 no longer holds them together. The bond turns, and when the energy is gone, it closes again as *trans*.

::: figure fig:imi-retinal-turns {fig=o2-03-retinal-turns width=1 interactive=retinal-turns}
The chain before and after the light, seen from the side. In the pocket the bent form is twisted, by 41 degrees at the bond 11-12. You can turn the bond in small steps and watch the distance between the two ends.
:::

Look at the place of the lysine. The nitrogen atom is fixed at one end of the dye, and the ring sits firmly at the other end. When the chain stretches, one of the two has to give way, and it pushes on the protein. This push is the signal. It is a small thing: from the carbon atom at the ring to the last one of the chain it is 10.0 Å in the bent form of the crystal. If only this one bond turns to *trans* and all the rest stays as it is, it becomes 11.1 Å (@fig:imi-retinal-turns).

::: misconception mis:imi-light-breaks
"The light breaks the bond between the dye and the protein." No, not in this step. The light turns the C=C at atoms 11 and 12, and the C=N to the lysine is still closed. It opens later, in the dark, and what opens it is water (@sec:imi-round). The two steps have different places in the molecule and different causes.
:::

## Water opens the bond {#sec:imi-round}

After the push the molecule is of no use for the next particle of light. It must go away, and a fresh bent one must come. Now you see why an imine is the right bond for the work.

::: figure fig:imi-cycle {fig=o2-03-cycle-of-the-eye width=1}
The round of the dye. Light does one step, and all the others go in the dark. The two steps at the bond C=N are the ones of this chapter, forward and back.
:::

After the light, the ion of the imine loses its proton, and the band jumps back to 380 nm. The red protein becomes yellow, and later it has no colour [@hong2023]. The pocket opens a little, and water comes in. It does what it always does with an imine: it adds, and the amine leaves. The straight retinal goes out, and the lysine is free. In other proteins of the eye the retinal is bent again, in several steps. Then a fresh bent molecule comes into the pocket, and the lysine takes it. Now the round of @fig:imi-cycle is closed. Without the water that opens the bond, each molecule of rhodopsin could work only once [@hong2023].

Here is a bond that must hold in the dark, may open after the light, and must close again. An amide would hold for years. A hydrogen bond would not hold for a second. The imine is between them, and what decides is whether water can come near.

::: example ex:imi-cut-bond
**Is the bond needed?** *Somebody makes an opsin in which the lysine 296 is exchanged for glycine. Glycine has no side chain. Then a separate small molecule is put in: the imine of 11-*cis*-retinal with an amine that has a short chain. What do you expect to see?*

*Solution.* If the dye only has to sit in the pocket with a proton on its C=N, then it should work, even when nothing ties it to the protein. If the tie itself is needed for the push, nothing should happen.

*What was found.* The protein took the small molecule and became a pigment. In the light it could start the signal, with 30 to 40 % of the strength of the normal one [@zhukovsky1991]. So the tie is a help, and the shape does the work.

*Check yourself.* Is this in conflict with our sentence about the push? No. The dye fills the pocket, and when it stretches, it pushes on all walls and not only on the lysine.
:::

::: figure fig:imi-check-form {fig=o2-03-check-which-form width=1}
For the check: three bands, A, B and C, without names.
:::

::: check chk:imi-eye
1. Give each band in @fig:imi-check-form its form: imine without a proton, imine with a proton in solution, imine with a proton in the pocket.
2. What does the light change in retinal, and what changes at the C=N in that moment?
3. A solution of the imine of retinal takes up light at 440 nm. You add a base, and the band moves to 380 nm. What has happened? Can you bring it back?
4. How many kJ/mol lie between 560 nm and 420 nm? Which of the two needs more energy?
:::
