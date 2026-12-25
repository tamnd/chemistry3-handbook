---
title: From a Sum to a Spectrum
---

One colour writes one wave. A lamp has many colours, and the detector gets them all at once. It cannot say "this part of me is from the red". It has one number at each moment, the sum. How do we get back from the sum to its parts?

## Two colours swell and fade {#sec:ift-swell}

Start with two. One has $\qty{1000}{cm^-1}$ and the other $\qty{1125}{cm^-1}$. In a path of 80 µm the first makes 8 waves and the second makes 9.

::: figure fig:ift-two-colours {fig=a3-07-two-colours-beat width=1}
Two waves and their sum, over 160 µm of path difference. The steady half of the light is left out here and in all later pictures.
:::

At zero both are at the top. After 40 µm the first has made 4 waves and the second 4 and a half. One is up while the other is down, and the sum is nearly flat. After 80 µm the second is ahead by one whole wave, and both are at the top again.

This is the guitar. The sum swells each time when one wave has won a whole turn on the other. That takes the path $1/(1125 - 1000) = \qty{0.008}{cm}$, or 80 µm. In general, two lines with the distance $\Delta\tilde\nu$ swell once in the path
$$\delta_\mathrm{swell} = \frac{1}{\Delta\tilde\nu}.$$ {#eq:ift-swell}
The nearer the lines, the longer the way from swell to swell. You already see where the answer to the prediction will come from.

## A lamp makes a flash {#sec:ift-flash}

Now all colours of a hot lamp together, hundreds of them, with no gap between them.

::: figure fig:ift-flash {fig=a3-07-white-light-flash width=1}
Above, thirteen of the many waves. Below, the sum of all, for a model of a lamp. They agree at one place only.
:::

At zero each wave is at its top, whatever its length, because no beam is late. So they all add up, and the detector gets a flash. A few micrometres further on, some are up and some are down, and the sum is nearly nothing. The waves never agree again. A crowd that begins to clap together is out of step after a few beats, if everybody has his own speed.

This helps the instrument, by the way. One colour could not tell where zero is (@pit:ift-bright-again). The flash can. It stands in the record like a flag: here both ways are equally long.

The whole record is the *interferogram* (@def:fou-interferogram). It looks poor. A flash, and to both sides a long tail with a little trembling. Somebody who sees it for the first time takes the flash for the signal and the tail for noise. It is rather the other way round: the flash says that there is a lamp, and the tail has the lines. If a gas takes away the light at one narrow place, then one wave is missing from the crowd. In the flash nobody misses it, one of hundreds. But far out, where the others have put each other out, you see the hole that it has left.

## How much of you is in here? {#sec:ift-ask}

Now back. We have the sum, and we want to know how much of a certain wave is in it. We ask the sum, one wave after the other: *how much of you is in here?*

The question is a small computation. Write the wave under the sum, place for place. Multiply each pair, and add all products.

::: figure fig:ift-ask {fig=a3-07-ask-for-one-colour width=1}
Eight readings of a sum, multiplied by three waves. The products are bars, and at the right is what they add up to.
:::

::: example ex:ift-eight-readings (Find two waves with a pencil)
*The question.* A detector gave eight readings: 3, 0.71, 0, −0.71, −3, −0.71, 0, 0.71. Which of the waves with 1, 2 and 3 turns are in them, and how much of each?

*Multiply and add.*

| Place | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Sum |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| readings | 3 | 0.71 | 0 | −0.71 | −3 | −0.71 | 0 | 0.71 | |
| wave 1 | 1 | 0.71 | 0 | −0.71 | −1 | −0.71 | 0 | 0.71 | |
| product | 3 | 0.5 | 0 | 0.5 | 3 | 0.5 | 0 | 0.5 | **8** |
| wave 2 | 1 | 0 | −1 | 0 | 1 | 0 | −1 | 0 | |
| product | 3 | 0 | 0 | 0 | −3 | 0 | 0 | 0 | **0** |
| wave 3 | 1 | −0.71 | 0 | 0.71 | −1 | 0.71 | 0 | −0.71 | |
| product | 3 | −0.5 | 0 | −0.5 | 3 | −0.5 | 0 | −0.5 | **4** |

*Divide by half the number of places,* here by 4. That gives 2, 0 and 1.

*The answer.* Twice the first wave, nothing of the second, once the third. And so it was made: we had added $2 \times$ wave 1 and $1 \times$ wave 3 before we showed you the numbers.
:::

Why does it work? Look at the products of the first wave. They are never negative. Where the wave is up, the reading is up, and where the wave is down, the reading is down, and minus times minus is plus. The wave finds itself, at every place. With the second wave it is different. Sometimes the two agree and sometimes they disagree, and in the end they cancel. A wave that is not in the sum gets nothing.

A question remains with the third wave. It has some negative products, although it is in there. These come from the first wave, which disturbs. But over a whole length the disturbance adds up to zero, and what stays is the third wave's own part. In @exr:ift-why-it-works you show that this is no luck.

This is the whole secret of the box in the laboratory. The computer puts the question for each wavenumber, some thousand times, and plots the answers side by side. That plot is the spectrum. The computation is called a *Fourier transform*, and there is a fast way to do it (@sec:fou-fast-way). The letters FT in FTIR come from it.

::: figure fig:ift-sum-and-spectrum {fig=a3-07-sum-and-spectrum width=1}
Above, the sum of three lines, computed for a path of 500 µm. Below, the answers to the question for 700 different waves.
:::

So which is the measurement, the upper picture or the lower one? The detector wrote the upper one. The lower one was computed from it. But nothing was added and nothing was lost. The two say the same in two languages. (And since a computer stands in between, you may ask it to show you the sum. Most programs have a button for it. When a spectrum looks odd, it is a good place to look first.)

::: figure fig:ift-both-at-once {fig=a3-07-both-at-once width=1 interactive=both-at-once}
Two lines and their sum. In the moving figure you push the second line and change its height, and both pictures answer.
:::

There is one thing to see in @fig:ift-both-at-once before you go on. Pull one line down to nothing, and the sum changes *everywhere*, from the first place to the last. Each line of the spectrum lives in all places of the sum. And each place of the sum has something of all lines. That is why there is no use in asking which part of the sum is "the C=O".

::: figure fig:ift-check-which {fig=a3-07-check-which-spectrum width=1}
Above, three sums. Below, three spectra, in another order.
:::

::: check chk:ift-which
Look at @fig:ift-check-which.

1. Which spectrum belongs to A, which to B and which to C?
2. How do you see the distance of the two lines in the sums?
3. In C the sum swells again only near the end. At which path difference will it be at full height again, if the lines are at 1000 and $\qty{1040}{cm^-1}$?
4. What would B look like if its line stood at 2200 in place of 1100?
:::
