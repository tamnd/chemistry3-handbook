---
title: Half in a Hundred and Forty Days
---

Radium is faithful. Its salts gave the same reading year after year. Polonium is not. Whoever measured it in spring found less of it in autumn. This was a nuisance for the chemists, and for us it is a gift: here we can watch a clock run.

## Polonium fades {#sec:fog-polonium-fades}

Marie Curie gave the number in her lecture of 1911. Polonium disappears by half in 140 days [@curielecture1911]. Half of what? Of what is there at the moment when you begin to look.

::: figure fig:fog-polonium {fig=p10-01-polonium-fades width=1 interactive=polonium-fades}
The share of polonium-210 that is left. After each half-life there is half of what was there before. The ring stands at the 140 days of the lecture. The curve is a model with the half-life of a table of our time, 138.376 days.
:::

Look at the steps. 100, 50, 25, 12.5: they get smaller, and they are never zero. In each step the same *share* goes, and not the same amount. You know this from chemistry. It is a reaction of first order with its half-life $t_{1/2}$ (@def:fas-half-life). There a warm day changes the half-life. Here nothing does. So one formula with one number per nuclide is all we need:

$$\frac{N}{N_0} = \left(\frac{1}{2}\right)^{t/t_{1/2}}$$ {#eq:fog-share-left}

$N_0$ is the number of atoms at the start and $N$ the number after the time $t$. The exponent is the number of half-lives that have passed, and it need not be whole. Why a crowd of atoms keeps this rule, when no single atom knows it, is told in @sec:dec-many-atoms and, with the mathematics, in Chapter 3.

::: example ex:fog-polonium (Was 140 days right?)
Take the measured half-life of our time, 138.376 days. How much polonium is left after the 140 days of the lecture?

$$\frac{t}{t_{1/2}} = \frac{140}{\qty{138.376}{}} = \qty{1.0117}{}, \qquad \frac{N}{N_0} = \left(\frac{1}{2}\right)^{\qty{1.0117}{}} = \qty{0.496}{}.$$

So 49.6 percent is left, where she said 50. The number of 1911 is good to about one percent.

*Check:* 140 days are a little more than one half-life, so a little less than half must be left.
:::

The rule works on the Christmas of @sec:fog-a-christmas, too. The strong part halved in about four days, and it stood for three weeks. That is a little over five half-lives, and $(1/2)^{5.25} = 0.026$. No wonder that they found nearly nothing.

## Four numbers for four nuclides {#sec:fog-four-nuclides}

This chapter needs four kinds of atoms. Here is what is known about them. The numbers are given, and we ask you to take them as they are. Chapter 3 shows how one gets a half-life of billions of years without waiting for it.

| Nuclide | Half-life | Decays per second in 1 g | Energy of its own step |
| :--- | ---: | ---: | ---: |
| uranium-238 | $4.468\times 10^{9}$ years | $1.24\times 10^{4}$ | 4.27 MeV |
| thorium-232 | $1.40\times 10^{10}$ years | $4.07\times 10^{3}$ | 4.08 MeV |
| radium-226 | 1,600 years | $3.66\times 10^{10}$ | 4.87 MeV |
| polonium-210 | 138.376 days | $1.66\times 10^{14}$ | 5.41 MeV |

: Four nuclides. Half-lives and energies from the data service of the International Atomic Energy Agency [@iaealivechart2026]. The third column is computed from the half-life and the mass of the atom.

For the number of decays per second we write $\mathcal{A}$, and its unit is the becquerel: 1 Bq is one decay in a second. This is the count that the current of @sec:fog-air-that-conducts could only hint at.

Read down the table. The shorter the half-life, the more decays. Thorium has the longest and is the weakest, polonium has the shortest and is the strongest. It must be so. If a store empties fast, much comes out in each second.

*Why is there any radium?* The Earth is far older than 1,600 years. All radium of the first days is gone. But uranium makes new radium all the time, and in an old rock it is made just as fast as it decays. So its amount follows that of the uranium, and per second the same number of atoms of each decay. This is what we used in @ex:fog-a-few-decigrams, and Chapter 3 tells it in full.

::: example ex:fog-five-million (Five million times?)
The lecture of 1911 says that solid radium salts are about 5 million times as active as the same weight of uranium [@curielecture1911]. Does the table agree?

*For the first step only.* $3.66\times 10^{10} / 1.24\times 10^{4} = 2.9\times 10^{6}$, so 2.9 million.

*For what is in the glass.* A radium salt that is a month old and shut in tight holds its daughters too. Four alpha decays then belong to each decay of radium. Old uranium comes with uranium-234, and that makes two. So the ratio of the alphas is $2.9\times 4/2 = 5.9$ million.

*Compare:* 2.9, 5 and 5.9. The number of the lecture lies between our two. We must not say more. The second way of counting is ours, and she did not count alphas. She measured a current, and the four alphas do not make the same number of ions.
:::

Remember this kind of comparison. *A million times as active* is no complete sentence. One must say: of what, for the same mass or for the same number of atoms, and with or without the daughters.

## A ladder of half-lives {#sec:fog-ladder}

::: figure fig:fog-ladder {fig=p10-01-ladder-of-half-lives width=1}
Seven half-lives on a scale of powers of ten, from polonium-214 to thorium-232. Four thin lines help you to find your way: a second, a day, a human life and the age of the Earth.
:::

Polonium-214 lives for 0.16 milliseconds, thorium-232 for 14 billion years. The one is $2.7\times 10^{21}$ times the other. No other property of matter that you have met in this series spreads so far. And both are the same event: an alpha particle leaves. What makes the one wait so long is a question for Chapter 2.

Look at the two kinds of polonium. They have the same protons and the same chemistry. They differ by four neutrons, and by a factor of $7\times 10^{10}$ in the half-life. So the name of the element does not tell you the half-life. You need the mass number, too.

## Warm all day {#sec:fog-warm-all-day}

In 1903 Pierre Curie and Albert Laborde found that a radium salt is always warmer than the room, by 1.5 degrees in their vessel [@curie1904, page 64]. Nothing burns, nothing is used up that a balance could notice, and it goes on day after day. That shook people more than all rays. Becquerel said at the end of that year that the source of this energy was a riddle [@nobelbecquerel1903].

Now the answer to your guess from the beginning.

::: example ex:fog-heat-of-radium (A cup of tea)
One gram of radium has $3.66\times 10^{10}$ decays in each second, and each one brings 4.87 MeV. An MeV is $1.602\times 10^{-13}$ J. How warm does it make 200 g of tea in a day, if no heat is lost?

$$P = \qty{3.66e10}{}\ \text{s}^{-1}\times \qty{4.87}{}\times \qty{1.602e-13}{}\ \text{J} = \qty{0.0285}{}\ \text{W}$$

A day has 86,400 s, so we get 2,470 J. Water takes 4.18 J for each gram and degree:

$$\Delta T = \frac{\qty{2470}{}}{200\times \qty{4.18}{}} = \qty{3.0}{}\ \text{degrees}.$$

So it is the first guess: a few degrees. In a real cup you would notice nothing, because hot tea loses this much in some minutes.

*Check:* the same power is 25 calories in an hour. The lecture of 1911 has 118 [@curielecture1911]. That is nearly five times as much. Again it is the daughters. The next three alpha steps bring 5.59, 6.11 and 7.83 MeV, and all four together give 0.143 W or 123 calories in an hour. For a measurement of 1911 this is close.
:::

::: figure fig:fog-warm {fig=p10-01-warm-all-day width=1}
Heat that one gram of radium has given off, for its own step only. The dashed line is all the heat in a tea light, 570 kJ by the estimate of P2. After 231 days radium has given as much, and it goes on.
:::

A match gives about 1.9 kJ (@exr:hea-candle-match), so a gram of radium gives a match and a third in a day. A tea light is much stronger: 40 W against 0.03 W. But the tea light is empty after four hours. Radium needs 1,600 years for the first half. Add it all up, and one gram brings $2.1\times 10^{9}$ J by its first step, over 40,000 times as much as a gram of wax.

So a decay is a feeble fire and an enormous store. This also tells you where the energy cannot come from: no chemical bond has a hundred-thousandth of it. It comes from the nucleus, and Chapter 2 weighs it.

::: check chk:fog-half-of-what
@fig:fog-check-half shows the activity of an invented sample. The first reading is from day 2.

1. What is the half-life?
2. On which day is the reading 90?
3. A friend looks for the day on which the curve is at 50, "because half-life means 50 percent". What is wrong?
4. You begin to read on day 5 and not on day 2. Do you get another half-life?

::: figure fig:fog-check-half {fig=p10-01-check-half-of-what width=1}
Activity against time, for the check. The sample and its numbers are invented.
:::
:::

You can now read a half-life from a curve and say what it means for a gram. One thing we have passed over in silence. These people held the glasses in their hands.
