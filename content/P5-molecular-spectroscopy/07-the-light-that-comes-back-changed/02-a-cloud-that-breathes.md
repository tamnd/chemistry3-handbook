---
title: A Cloud That Breathes
---

A magnet can pull a nail that is no magnet. It makes one of it first. Light does the same with a molecule that has no dipole.

## The light makes its own dipole {#sec:ram-makes-a-dipole}

The field of light pulls the electrons to one side, and half a swing later to the other side. The heavy nuclei stay. So a molecule in light has a dipole that swings, even if it had none before:
$$ \mu = \alpha_\mathrm{p}\,\mathcal{E}. $$ {#eq:ram-dipole}
The number $\alpha_\mathrm{p}$ says how soft the cloud is. You know it from Q1 as the polarizability (@def:nud-polarizability).

::: figure fig:ram-makes-a-dipole {fig=p5-07-light-makes-a-dipole width=1}
Three moments of one swing of the light, drawn by hand and not to scale. The field pulls the cloud up, lets it go, and pulls it down. The molecule has equal ends, and still it has a dipole twice in each swing.
:::

A dipole that swings sends out light, with the beat with which it swings. If $\alpha_\mathrm{p}$ is a fixed number, the dipole goes exactly with the field. Then the light that comes out has the colour of the lamp. This is Rayleigh light.

But is $\alpha_\mathrm{p}$ a fixed number? The atoms are in motion. When a bond is long, its electrons are held less tightly.

::: figure fig:ram-long-and-short {fig=p5-07-cloud-long-bond-short-bond width=1}
Hydrogen at three distances. Pushed together into one nucleus it would be helium, and far apart it is two atoms. The numbers below are the measured polarizabilities [@cccbdbpolarizability2026], and the area of each cloud is drawn to them.
:::

Look at the numbers in @fig:ram-long-and-short. The two electrons are the same in all three pictures. With both protons in one place the cloud has a softness of 0.21 Å³. In the molecule it is 0.79, and for two atoms that are far apart it is 1.33. So on the way from short to long the cloud gets softer. In a dance the bond goes a little way to both sides, and the cloud gets softer and harder with it. The cloud *breathes*.

## One swing, three notes {#sec:ram-three-notes}

Now put the two motions together. The light swings fast, and the molecule dances slowly. For nitrogen in violet light the light swings about 11 times while the molecule dances once. What does the dipole do?

::: figure fig:ram-three-notes {fig=p5-07-three-notes-from-one-swing width=1 interactive=three-notes-from-one-swing}
Computed curves. Top: a dipole that swings with the light, while its height breathes with the dance. Bottom: the same curve taken apart into three waves of steady height. One has the beat of the light, one is slower, and one is faster. The breathing is much exaggerated.
:::

The upper curve in @fig:ram-three-notes is a fast wave whose height goes up and down. Such a curve is not a pure tone. It is a sum of three pure tones, and you can prove it with one line from the school book.

::: derivation der:ram-three-notes (Where the new colours come from) {lean="none: a product of two cosines"}
*Line 1.* The field of the light is $\mathcal{E}_0\cos\omega_0t$. The dance changes the softness a little: $\alpha_\mathrm{p} = \alpha_0 + \alpha_1\cos\omega t$.

*Line 2.* The dipole is the product:
$$ \mu = \alpha_0\mathcal{E}_0\cos\omega_0t + \alpha_1\mathcal{E}_0\cos\omega t\,\cos\omega_0t. $$

*Line 3.* A product of two cosines is half the sum of two others, $\cos a\cos b = \tfrac12\cos(a-b) + \tfrac12\cos(a+b)$. So
$$ \mu = \alpha_0\mathcal{E}_0\cos\omega_0t + \tfrac12\alpha_1\mathcal{E}_0\cos(\omega_0-\omega)t + \tfrac12\alpha_1\mathcal{E}_0\cos(\omega_0+\omega)t. $$ {#eq:ram-three-notes}

The first term sends out Rayleigh light. The second one is light that is slower by just one beat of the dance: this is the new line of @sec:ram-two-days. The third one is faster by the same amount.
:::

You can hear this. When a tone of a loudspeaker gets louder and softer many times each second, there are more tones in the room than one. A radio station that lets the height of its wave follow a voice sends out light beside its own frequency, on both sides.

Look at the middle number, $\alpha_1$. If the dance does not change the softness, $\alpha_1$ is zero, and both new lines are gone. The new colours do not depend on how large $\alpha_0$ is. They depend on how much it *changes*.

This sum treats the molecule as a small ball on a spring. It gives the two new lines the same height, and this is wrong. For the right heights you need the levels, and they come in @sec:ram-gain-and-loss.

## What must change {#sec:ram-what-must-change}

::: law law:ram-cloud-must-change (The cloud must change) {evidence=lab:ram-rasetti-1929 lean="none: a selection rule, from F7 and the derivation of the three notes"}
A dance shows in Raman light in one step only if the polarizability of the molecule changes while the atoms pass their places of rest:
$$ \left(\frac{\mathrm{d}\alpha_\mathrm{p}}{\mathrm{d}q}\right)_0 \neq 0 . $$ {#eq:ram-slope}

*Limits:* small swings, and light whose colour the molecule does not absorb. The law says "can", and not how strongly.

*Evidence:* nitrogen and oxygen have no dipole in any place of their dance, and their lines stand on the plates of 1929.
:::

Compare this with the rule of Chapter 2 for infrared light. There the *dipole* must change. Here it is the *softness*. So for each dance you ask two questions. Does the charge swing? Does the cloud breathe?

::: figure fig:ram-slope {fig=p5-07-slope-of-the-cloud width=1}
The softness of the cloud of carbon dioxide against the displacement in two of its dances. The curves are drawn by us to show the form, not measured. Left: in step. The curve goes through the middle with a slope. Right: against each other. The curve is a valley, and in the middle it has no slope.
:::

Take carbon dioxide. In the dance in step both bonds get long together and short together. Long bonds make a soft cloud, and short ones a hard cloud. So the curve in the left half of @fig:ram-slope has a slope.

In the dance against each other one bond gets long while the other gets short. Half a swing later it is the other way round. But this is the same molecule, seen from behind! It must have the same softness. So the curve has the same height on the left and on the right, and in the middle it is flat. The softness changes a little, but it does so *twice* in each swing, and the light does not find the beat of the dance in it. The bend goes the same way: bent up is as soft as bent down.

::: figure fig:ram-dances-twice {fig=p5-07-dances-of-co2-twice width=1}
The four dances of carbon dioxide, asked two times. The wavenumbers are measured [@nistco2vib2026], and the answers follow from the drawings.
:::

In @fig:ram-dances-twice each dance has one yes and one no. Whatever is dark in one light is bright in the other. This is no accident of carbon dioxide, and @sec:ram-partners has the reason.

Now you also know what we meant in Chapter 6 with "another kind of light". The dance in step of carbon dioxide appears there as two lines, at 1285 and 1388 cm⁻¹, because twice the bend has nearly the same energy and mixes with it.

::: figure fig:ram-check-which {fig=p5-07-check-raman-or-infrared width=1}
For the check: five dances, with arrows for the atoms.
:::

::: check chk:ram-which-light (Check yourself)
1. Say for each of the five dances in @fig:ram-check-which: does it show in infrared light, in Raman light, in both or in neither?
2. A molecule has a large polarizability, and in one of its dances this does not change. What do you see in Raman light?
3. In a drawing like @fig:ram-slope the curve is a valley. How often in one swing of the atoms does the softness go up and down?
:::
