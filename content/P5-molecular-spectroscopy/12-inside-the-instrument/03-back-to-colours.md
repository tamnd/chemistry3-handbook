---
title: Back to Colours
---

## Ask for one colour at a time {#sec:ftr-ask-one}

You have a signal, and you want to know which colours are in it. You cannot see them. But you can *ask* for them, one after the other.

Do you want to know whether 2500 cm⁻¹ is in the light? Then draw the wave that this colour would make, the *trial wave*. Multiply the signal with the trial wave, place by place, and add up all the products. If the colour is there, signal and trial wave are up together and down together. Up times up is positive, and down times down is positive too. The products all pull in one direction, and the sum is large. If the colour is not there, the two waves run apart. Sometimes the product is positive and sometimes negative, and the sum is nothing.

That is the whole method. It is the mean of a turning arrow of @sec:wav-mean in work clothes.

::: example ex:ftr-three-by-hand (Three colours, twelve places)
A detector has written the signal at twelve places, one for each µm of $\delta$: 6, 1, −3, −2, −3, 1, and then the same six numbers again. Which of the colours 1667, 2500 and 3333 cm⁻¹ are in it?

**Solution.** In 12 µm these colours make 2, 3 and 4 full waves, so their values at the twelve places are simple numbers (@fig:ftr-multiply). Look at the first six places:

- *1667 cm⁻¹:* $6\times1 + 1\times0.5 + 3\times0.5 + 2\times1 + 3\times0.5 + 1\times0.5 = 12$. The other six places give 12 again. The sum is 24.
- *2500 cm⁻¹:* the first six places give $6 + 0 + 3 + 0 - 3 + 0 = 6$, and the other six give $-6$. The sum is 0.
- *3333 cm⁻¹:* $6 - 0.5 + 1.5 - 2 + 1.5 - 0.5 = 6$, twice. The sum is 12.

A wave with the height 1, multiplied with itself, would give 6 over these twelve places. So we divide by 6 and get the heights 4, 0 and 2.

*Two colours are in the light, and one is not.* Check it: four times the first wave and two times the third one, added up, gives 6, 1, −3, −2, −3, 1. Nothing is left over.
:::

::: figure fig:ftr-multiply {fig=p5-12-multiply-and-add width=1}
The signal of the example, the three trial waves, the products and their sums. Calculated.
:::

No spectrum appears in this table, only three numbers. But nobody stops you from asking for a hundred colours, or for sixty thousand. Plot the sum against the wavenumber of the trial wave, and *there* is your spectrum (@fig:ftr-sum-trial).

::: figure fig:ftr-sum-trial {fig=p5-12-sum-against-trial width=1}
The sum for each trial wave between 0 and 5000 cm⁻¹, for the twelve numbers of the example. The three dots are the three colours of the table. Calculated.
:::

The hills in this picture are wide, more than 500 cm⁻¹. Twelve micrometres are a short way. @sec:ftr-out-of-step is about that.

::: law law:ftr-back (The way back) {evidence=lab:ftr-from-the-raw-signal lean="none: the theorem of Fourier for the cosine, which the library Mathlib has in its own form"}
The brightness at a wavenumber is, up to a common factor, the sum of the signal times the trial wave of this wavenumber:
$$ S(\tilde\nu) \propto \sum_k I(\delta_k)\,\cos(2\pi\tilde\nu\delta_k). $$ {#eq:ftr-back}
Here $\delta_k$ are the places where the signal was read, on both sides of the spike.
:::

Compare it with @eq:ftr-sum. It is nearly the same formula. The mirror multiplies each colour with a cosine and adds over the colours. You multiply with the same cosine and add over the *ways*. Doing the same thing twice brings you back.

::: check chk:ftr-trial-wave
@fig:ftr-check-trial has a new signal at the same twelve places, and one trial wave.

1. Compute the products and the sum. Is this colour in the light?
2. The signal belongs to one single colour. How many full waves does it make in the twelve places, and what is its wavenumber?
3. A friend gets a small sum, not zero, for a colour that is not in the light. She has rounded all her numbers. Is she wrong?
:::

::: figure fig:ftr-check-trial {fig=p5-12-check-trial-wave width=1}
A signal, a trial wave, and an empty line for your products. Calculated.
:::

## A ruler made of light {#sec:ftr-ruler}

The sum needs readings at *equal steps* of the way. But a motor never runs quite evenly. How does the machine know where its mirror is, to a fraction of a micrometre?

It asks a light. A thin red line of known colour goes through the same plate and the same two mirrors. It has one colour only, so its signal is one endless, regular wave (@fig:ftr-red). Each time it reaches the same point of its wave, the machine reads the infrared detector once. If the mirror hurries, the marks come faster, and the steps stay equal. The red light is shut up inside the housing, and nobody ever has to see it: the lid stays on.

::: figure fig:ftr-red {fig=p5-12-laser-counts-the-way width=1}
A red line of light measures the way of the mirror. Each wave of the red signal gives one reading of the infrared signal. A drawing, not to scale.
:::

This is also why the places in such a spectrum are so good. The ruler is not made of steel, which grows when the room gets warm. It is a wave of light, and its length is known to many digits.

But the steps of the ruler set a limit. A wave needs *two readings* to be known: one for up and one for down. If it swings faster, it hides between the readings, and turns up at a wrong place, as a slower wave that is not there (@der:wav-nyquist).

::: law law:ftr-points-per-wave (Two readings for each wave) {evidence=xp:ftr-gas-library lean="none: a full turn is 1, which the library Mathlib has"}
A signal that is read once for each step $\Delta\delta$ shows the right places only up to
$$ \tilde\nu_\text{largest} = \frac{1}{2\,\Delta\delta}. $$ {#eq:ftr-points}
Brighter colours above this limit must be kept away from the detector by a filter.
:::

::: example ex:ftr-largest-wavenumber (How far does the scale go?)
The red light has 15,798 waves in a centimetre, measured in a vacuum. The machine takes one reading for each of them. Up to which wavenumber can you trust its spectrum? How many readings does it need for 4.15 cm of the way?

**Solution.** The step is $1/15{,}798$ cm, that is 0.633 µm. So
$$ \tilde\nu_\text{largest} = \tfrac12\times15{,}798\ \mathrm{cm^{-1}} = 7899\ \mathrm{cm^{-1}}. $$
All shakes of all molecules lie below 4500 cm⁻¹, so there is room enough. The readings: $4.15\times15{,}798$, about 65,500.

*This is where the sixty thousand points come from.* F5 Chapter 7 has 7901 cm⁻¹ for the same red light. It used the length of the wave in air, 632.8 nm. In air a wave is a little shorter than in a vacuum, by three parts in ten thousand, and there are a few more of them in each centimetre. Wavenumbers in tables are those of the vacuum.
:::

## From the raw signal to the band {#sec:ftr-to-the-band}

Now do it with the signal of the opening. This time there are four steps (@fig:ftr-to-hcl).

::: figure fig:ftr-to-hcl {fig=p5-12-from-raw-to-hcl width=1}
From the raw signal to the band of hydrogen chloride. First the signal, then the light at each wavenumber with the gas, and thin and grey behind it the same without gas, then the ratio of the two, and at last the absorbance. The enlarged pieces show one pair of twins. Calculated with all points.
:::

1. *Two signals.* The machine records one with the gas and one with the empty tube.
2. *Two sums.* The computer asks for each colour, in both of them. What comes out is not yet what you know from books. It is the light that reaches the detector: the curve of the rod, bent by the plate and the detector, with thin cuts where the gas is. This is called a *single beam*.
3. *One ratio.* It divides the curve with the gas by the curve without it, colour by colour. The rod drops out, the plate drops out, the detector drops out. What is left is the share $I/I_0$ that the *gas* lets through.
4. *One logarithm.* The [[absorbance]] is $-\log_{10}(I/I_0)$. Now you can compare the heights with an amount.

What a pity if somebody shows you only the last picture! A spectrum is *made*, and not photographed. This is no reason to distrust it. Each step can be undone, and nothing is added. But at each step somebody has chosen something: which empty tube, how many points, how to end the signal. The next two sections are about these choices.

(The formula of the first step needs the signal on both sides of the spike. Many machines record one side and use it twice. In a real machine the two sides are not quite alike, because a glass plate delays each colour a little differently. A small correction takes care of that, and we leave it out.)
