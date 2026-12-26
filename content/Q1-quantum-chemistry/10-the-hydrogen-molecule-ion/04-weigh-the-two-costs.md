---
title: Weigh the two costs
---

Chapter 1 weighed two costs to find the size of an atom. A small room costs energy of motion, and being far from the nucleus costs energy of place. The same two are on the scales here, and the push of the two protons is part of the second one. What does the bond do to each of them?

## Which one goes down? {#sec:ion-two-costs}

We take the exact answer, so that nobody can blame the guess. @fig:ion-two-costs has three curves: the kinetic energy of the electron, the potential energy, and their sum.

::: figure fig:ion-two-costs {fig=q1-10-weigh-the-two-costs width=1}
The two costs along the distance, exact, and each one counted from the free atom and a far proton. Red: kinetic energy. Green: potential energy with the push of the protons in it. Black: the sum, which is the curve of Section 10.1. In the shaded part the kinetic energy is lower than in the atom and the potential energy is higher.
:::

Come in from the right and read slowly.

*From far away to about 3.7 bohr* the kinetic energy is lower than in the atom, and the potential energy is *higher* than in the atom. The sum falls, so the atoms are being drawn together, and all of the gain is kinetic. Both curves turn on this part of the road: the potential energy is highest near 5.1 bohr, and the kinetic energy is lowest near 4.3 bohr.

*Between 3.7 and 2.7 bohr* both are lower than in the atom. *Below 2.7 bohr* the kinetic energy is *higher* than in the atom, and it goes on climbing.

*At the best place,* 2.00 bohr, everything is the other way round from the beginning. The kinetic energy is 0.603 $E_\mathrm{h}$, against 0.5 in the atom. The potential energy is −1.205, against −1.

So the answer to the prediction of this chapter is "higher". If you said "lower", you have a good nose. It is lower along the first part of the road, and that part of the road is what brings the atoms together.

## The bond in three steps {#sec:ion-three-steps}

A curve tells you what happens and not why. For the why we use our guesses. We build the molecule at 2 bohr in three steps and let the electron do one new thing in each.

::: figure fig:ion-three-steps {fig=q1-10-three-steps-of-a-bond width=1}
The three steps at 2 bohr. Top: what the function is allowed to do. Bottom: how each step changes the kinetic energy (red), the potential energy (green) and the sum (black), in electronvolts.
:::

**Step 1. Share.** The two functions are unchanged, and the electron spreads over both. Its room is larger now, and a larger room is a cheaper room. On the line between the protons the sum is also flatter than one atom, and a flat wave has little energy of motion. The kinetic energy falls by 3.10 eV. The potential energy *rises* by 1.63 eV, for charge left the protons, as you saw on the map. Together the electron gains 1.46 eV.

**Step 2. Shrink.** Now the electron has too much room for its own good. Each atom of the pair may get smaller. We let the exponent change, $\mathrm{e}^{-r}$ to $\mathrm{e}^{-\zeta r}$, and take the best $\zeta$ by the variational principle. It is 1.24: both atoms shrink by a fifth. The cloud comes back to the protons and gets much of their pull, 6.36 eV. The smaller room costs 5.47 eV. The gain is 0.89 eV.

**Step 3. Settle.** At last the function may take any form that it likes to have in the wave equation. It leans from each proton towards the other. The gain is 0.44 eV, and the sum of the three steps is 2.79 eV, the depth of the exact curve.

| | Kinetic, eV | Potential, eV | Sum, eV |
| --- | --: | --: | --: |
| 1 share | −3.10 | +1.63 | −1.46 |
| 2 shrink | +5.47 | −6.36 | −0.89 |
| 3 settle | +0.41 | −0.85 | −0.44 |
| together | +2.78 | −5.57 | −2.79 |

(Each number is rounded by itself, so a sum may be off by 0.01.)

Look at the first line and at the last. They have opposite signs in both columns. If you see the last line only, the pull of the protons made the bond. If you see how the bond *began*, sharing made it, and the pull came afterwards. @fig:ion-in-steps goes through the steps one by one.

::: figure fig:ion-in-steps {fig=q1-10-bond-in-three-steps width=1 interactive=bond-in-three-steps}
Go from the free atom to the molecule in three steps. On the left is the function along the line through the protons, and on the right the two costs and their sum.
:::

One warning belongs to the picture. The steps are *ours*. No molecule goes through them one after the other, and you could cut the way into other pieces. The two ends are facts, and the cut is a choice.

::: example ex:ion-let-them-shrink (Let the atoms shrink, with one line)
*Do we need a new calculation for every size?* No. Stretch or shrink a whole drawing, and its energies change in a simple way. Shrink all lengths by $\zeta$. The kinetic energy grows by $\zeta^2$, for it goes with one over a length squared. The potential energy grows by $\zeta$, for it goes with one over a length. So from the energies $E_\mathrm{k}$ and $E_\mathrm{p}$ of the unchanged functions at $R$ you get
$$ E(\zeta) = \zeta^2E_\mathrm{k} + \zeta E_\mathrm{p} \quad\text{at the distance } R/\zeta. $$ {#eq:ion-scale}

*The best size.* The slope over $\zeta$ is zero at $\zeta = -E_\mathrm{p}/(2E_\mathrm{k})$, and there $E = -E_\mathrm{p}^2/(4E_\mathrm{k})$.

*Put numbers in.* At 2.48 bohr the unchanged functions have $E_\mathrm{k}$ = 0.3827 and $E_\mathrm{p}$ = −0.9476 $E_\mathrm{h}$. So
$$ \zeta = \frac{\qty{0.9476}{}}{2 \times \qty{0.3827}{}} = \qty{1.238}{}, \qquad E = -\frac{\qty{0.9476}{}^2}{4 \times \qty{0.3827}{}} = \qty{-0.5866}{}\,E_\mathrm{h}, $$
at the distance $2.48/1.238 = 2.003$ bohr.

*Judge it.* That is 106.0 pm and a depth of 2.35 eV, and with unchanged atoms it was 131.9 pm and 1.76 eV. One number to turn has repaired the length and a good half of what was missing. (With more figures the energy is −0.58651.)
:::

## A rule for every bond {#sec:ion-virial}

The last line of the table looks too neat to be chance: +2.78, −5.57, −2.79. One, minus two, minus one. It is the rule of Chapter 1 again, and we can prove it now.

::: derivation der:ion-virial (The half rule for molecules)
*Step 1. Shrink the right answer.* Take the exact function at the distance $R$ and shrink the drawing by $\zeta$. By @eq:ion-scale this gives $\zeta^2E_\mathrm{k} + \zeta E_\mathrm{p}$ at the distance $R/\zeta$.

*Step 2. The shrunk function is a guess* for the distance $R/\zeta$. So its energy cannot lie below the exact curve there:
$$ \zeta^2E_\mathrm{k} + \zeta E_\mathrm{p} \ge E(R/\zeta). $$

*Step 3. They touch at $\zeta = 1$.* Two smooth curves that touch and do not cross have the same slope there. The slope of the left side is $2E_\mathrm{k} + E_\mathrm{p}$. The slope of the right side is $-R\,\dfrac{\mathrm{d}E}{\mathrm{d}R}$. So
$$ 2E_\mathrm{k} + E_\mathrm{p} = -R\,\frac{\mathrm{d}E}{\mathrm{d}R}. $$

*Step 4. Use $E = E_\mathrm{k} + E_\mathrm{p}$* to get each part from the curve:
$$ E_\mathrm{k} = -E - R\,\frac{\mathrm{d}E}{\mathrm{d}R}, \qquad E_\mathrm{p} = 2E + R\,\frac{\mathrm{d}E}{\mathrm{d}R}. $$ {#eq:ion-virial}
:::

::: law law:ion-virial (The virial theorem at the lowest place) {evidence=lab:ion-the-true-curve lean="none: the derivation uses the exact function of a molecule; planned for the Lean phase of the volume"}
Where the curve of a molecule is lowest, and also where the atoms are far apart, the slope term is zero, and
$$ E_\mathrm{k} = -E, \qquad E_\mathrm{p} = 2E. $$
:::

This is the **virial theorem** for a molecule. It holds for every molecule with nuclei that stand, whatever its size.

::: figure fig:ion-half-rule {fig=q1-10-half-rule-at-the-lowest-point width=1}
The ratio of the potential to the kinetic energy along the distance, exact. It is −2 at the lowest place and far away, and nowhere else.
:::

Read what it says about bonds. If a bond has the depth $D$, the kinetic energy in the molecule is *higher* by $D$ than in the atoms, and the potential energy is lower by $2D$. This is so for $\ce{H2+}$, for $\ce{N2}$ and for table salt. A statement that holds for every bond cannot tell you what is special about one of them. It is like the sentence "the winner had the most points". It is right, and nobody learns from it how the game was won.

::: example ex:ion-costs (Both costs at the best place)
*From the depth by itself.* The exact curve is lowest at −0.60263 $E_\mathrm{h}$. By the law $E_\mathrm{k} = 0.60263$ and $E_\mathrm{p} = -1.20527$. The program that adds up the two areas finds the same numbers.

*For our guesses.* With the best size of the functions $E_\mathrm{k}$ = 0.5865 and $E_\mathrm{p}$ = −1.1730: the rule holds, because we let the size find its best value. With unchanged functions, at their own best distance, $E_\mathrm{k}$ = 0.3827 and $E_\mathrm{p}$ = −0.9475. The rule is broken. A guess that is not allowed to shrink cannot obey a rule about shrinking.
:::

## What experts still argue about {#sec:ion-two-stories}

Two stories are told about the numbers of this section, and you will meet both (@fig:ion-stories).

::: figure fig:ion-stories {fig=q1-10-two-stories width=1}
Two stories of one bond. Each line has a fact of this chapter and what each story makes of it.
:::

The first is older. Charge gathers between the nuclei, both nuclei pull at it, and the potential energy falls. The virial theorem seems to say so, and many books do.

The second says that the potential energy is the wrong place to look. Hans Hellmann had this thought in 1933, and Klaus Ruedenberg worked it out from 1962 on [@nordholm2020]. The atoms come together because a shared electron has less energy of motion. The shrinking is an answer to this gain, and only the shrinking turns the signs round. In their way of cutting, about 66 percent of the binding energy of $\ce{H2+}$ and $\ce{H2}$ comes from the sharing [@levine2020]. In ours it was a half. The cut is a choice, as we said.

For hydrogen the numbers are not in dispute. The dispute is about the rest of chemistry. Daniel Levine and Martin Head-Gordon took bonds between heavier atoms apart in 2020, among them the bond between two carbon atoms in butane and the one in $\ce{F2}$ [@levine2020]. There the kinetic energy went *up* when the two pieces met, and the shrinking was worth next to nothing. The reason is the inner electrons. A hydrogen atom has none, and so it can shrink and be shared without treading on anybody. What stayed the same in all their cases is the sharing itself: the functions of the two sides add, and the energy falls. The two authors say that hydrogen is a special case. Others draw the lines between the steps in another way and still see the kinetic energy at work.

So keep apart what is known and what is argued.

- *Known:* the energies of each function at each distance, and the virial theorem.
- *Known:* without the adding of the two functions, that is without $\beta$, there is no bond in $\ce{H2+}$.
- *Argued:* how to cut the way from the atoms to the molecule into steps, and so which energy gets the credit.
- *Open for you:* whether "which one is the cause" is a good question at all. There is one energy, and we were the ones who cut it in two.

::: figure fig:ion-check-costs {fig=q1-10-check-costs width=0.95}
For question 1 of the check. The kinetic energy of the electron, exact, and four distances.
:::

::: check chk:weigh-the-two-costs
1. At which of the four distances in @fig:ion-check-costs is the kinetic energy lower than in the free atom? Is the molecule bound at these distances?
2. At the lowest place of a curve the energy is 4.75 eV below the separate atoms. By how much did the kinetic and the potential energy change?
3. At 3 bohr the exact energy is −0.57756 hartree, and the slope of the curve is 0.0342 hartree per bohr. Find $E_\mathrm{k}$ and $E_\mathrm{p}$.
4. Your friend says: "The virial theorem proves that the bond comes from the pull of the nuclei." Answer in two sentences.
:::

Our story rests on a guess and on an exact curve that you had to take on trust. It is time to look at that curve, and at its partner.
