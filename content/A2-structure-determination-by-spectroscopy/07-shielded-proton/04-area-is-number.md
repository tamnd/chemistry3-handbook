---
title: Area Is Number
---

## Why nobody reads the height {#sec:shi-area}

The place of a signal tells you about the neighbours. How many protons gave it? The tallest signal does not have to be the one with the most protons. A signal can be a single sharp needle, or it can be a wide comb, and the same number of protons can look like either of them.

Think of sand. Pour a cup of sand through a narrow funnel and you get a high, thin heap. Pour the same cup from a moving hand and you get a long, low one. The height is different, and the amount of sand is the same. In a spectrum the "amount of sand" is the *area* between the signal and the ground line.

::: figure fig:shi-area-by-squares {fig=a2-07-area-by-squares width=1}
Three signals on squared paper. They look different, and each covers 24 squares. Three protons gave each of them. Invented for this page.
:::

The reason is a simple sum. Every proton in the tube is a small magnet, and all of them have the same strength. In the coil each one makes the same small voltage, and the voltages add up. Twice the protons make twice the voltage. The neighbours decide *where* the area lies and *how* it is spread out. They do not decide how much of it there is.

## Steps over a spectrum {#sec:shi-steps}

No program shows you squares. It adds up the area from left to right and draws the sum as a second curve. Over an empty part the curve runs flat. At a signal it climbs. The height of the step is the area.

::: figure fig:shi-integral-steps {fig=a2-07-integral-steps width=1}
Ethyl heptanoate with the steps of its areas. The step of the last signal is set to 3. Measured: record 550 of the BMRB, by Francisca Jofre, Mark Anderson and John Markley, 400 MHz, in $\ce{CDCl3}$ [@bmrb2026]; we took means of 0.002 ppm and added up the areas ourselves.
:::

The computer does not know how many protons there are. It only knows ratios. So you choose one signal, give it a number, and all the others follow. Here the signal at 0.88 ppm stands where a $\ce{CH3}$ at the end of a chain stands, so we gave it a 3. The others come out as 1.9, 2.1, 2.2 and 9.2. Hydrogens come in whole numbers. So you round: 2, 2, 2, 9 and 3, together 18. The formula $\ce{C9H18O2}$ has 18 hydrogens. It fits.

Look at the numbers before the rounding. They are wrong by up to 12 percent. Nobody had to be careless for that. A good ordinary spectrum is like this. You may round 1.9 to 2. You may *not* round 2.5 to 2 or to 3. Then something is wrong: with the ground line, with the choice of the first number, with the purity, or with what @sec:shi-rest tells.

::: check chk:shi-areas
A substance has the formula $\ce{C10H14O}$. @fig:shi-check-areas has its five signals with areas in the units of the computer.

1. How many hydrogens does each signal have?
2. A friend sets the smallest area to 1 and is happy with it. Why is that right here, and when would it be wrong?
3. One signal of the five disappears when a drop of heavy water goes into the tube. Which one could it be?
:::

::: figure fig:shi-check-areas {fig=a2-07-check-areas width=1}
Five signals and five areas. The areas come from the computer and have no unit. Invented for this page.
:::

## Give them time to rest {#sec:shi-rest}

Here is a real spectrum that does not behave. 1,4-Dimethylbenzene has 4 hydrogens on the ring and 6 in the two $\ce{CH3}$ groups. Its two signals should have the areas 4 and 6. We added up the area in record 834 and found 4 to 7.6. The people who made the record wrote 4 to 7, with an uncertainty of 0.5 [@bmrb2026].

Was the sample dirty? Look at how the measurement goes. The instrument gives the protons a push and listens. Then it does the same again, and adds up what it hears. After a push the protons are out of order, and they need time until they are all back in line. This is called relaxation. For many protons the time is about a second, and for some it is several [@wikipedianmr2026]. If the next push comes too early, a part of the crowd is still on the way back and does not take part. The signal is too small.

If all protons were equally slow, the ratios would still be right. But they are not. In a $\ce{CH3}$ group three hydrogens sit close together, and each is a small magnet that disturbs the other two. That helps them to get back in line. The hydrogens on the ring of this molecule have fewer such neighbours. They need longer, and so they lose more.

::: figure fig:shi-not-rested {fig=a2-07-not-rested width=1}
The same molecule with long and with short pauses. With 20 s between the pushes both signals have their full area. With 3.5 s a part of the slow protons is still on the way back, and 4 to 6 becomes 2.8 to 5.4. Computed with times of 1.5 s for the quick protons and 3 s for the slow ones; these times are invented.
:::

We do not know that this is what happened to record 834. The file says that the instrument waited 2 seconds and listened for 1.5 seconds before it pushed again. So it is a likely reason, and one could test it: measure again with a longer pause. The authors wanted the places of the signals, and the places are right.

::: law law:shi-area-counts (Areas count protons) {lean="none: a statement about a measurement"}
The area of a signal is proportional to the number of its protons, if each of them had time to rest before the next push. As a rule of thumb the pause has to be five times the time that the slowest protons need.
:::

::: example ex:shi-xylene (A formula from areas that are not perfect)
A hydrocarbon has the mass 106.078 u, and the formula $\ce{C8H10}$ is the only one on the list. Two signals stand at 7.07 and 2.31 ppm, and the areas are 4 to 7. Which numbers of hydrogens fit?

The two numbers $a$ and $b$ have to add up to 10. The record gives $a/(a+b) = 4/11 = 0.36$. Go through the pairs. For 3 and 7 the share is 0.30, for 4 and 6 it is 0.40, for 5 and 5 it is 0.50. The measured share lies between the first two, and it does not choose.

Now ask a second question: can the molecule do it? By the place 2.31, the second signal is $\ce{CH3}$ or $\ce{CH2}$ beside a ring. If it is made of $\ce{CH3}$ groups only, its number is 3, 6 or 9. So 4 and 6 fit, with two equal $\ce{CH3}$ groups. For 3 and 7 no arrangement on a benzene ring gives only two signals. The error of the area is large, and the pair 4 and 6 is the only one left on the list.
:::

Notice what happened. The area did not decide. The formula, the place and the area *together* did.

## Two substances in one tube {#sec:shi-mixture}

In a mixture each molecule keeps its own signals. So the areas can weigh it. The only trap is the number of protons. A substance with nine equal protons shouts three times as loud as one with three.

::: example ex:shi-mixture (Thirty against forty-five)
A tube holds two substances. The first has a $\ce{CH3}$ group with an area of 30. The second has three equal $\ce{CH3}$ groups with an area of 45. Which one is there in the larger amount, and in what ratio?

The larger area belongs to the second substance. Do not stop there. Divide each area by the protons that made it.

First substance: $30/3 = 10$ for each proton. Second substance: $45/9 = 5$ for each proton.

So there are two molecules of the first for each one of the second. Two of three molecules, or 67 percent, are the first. Check: 20 molecules of the first and 10 of the second have $20 \times 3 = 60$ and $10 \times 9 = 90$ protons, and $60:90 = 30:45$.
:::

::: figure fig:shi-mixture {fig=a2-07-mixture width=1 interactive=mix-two-substances}
A mixture of the two substances of the example. Above: the spectrum with its two areas. Below: area divided by the number of protons, and that is the share. On the screen you change the mixture. Invented for this page.
:::

This is a balance for molecules, and it needs no pure sample to compare with. It counts *molecules*. If you want the shares by mass, multiply each share by the molar mass. How small an error one can reach with it, and what one has to do for that, is told in A3 and A11.
