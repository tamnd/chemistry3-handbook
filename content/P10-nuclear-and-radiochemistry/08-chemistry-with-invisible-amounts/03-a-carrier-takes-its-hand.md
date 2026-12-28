---
title: A Carrier Takes It by the Hand
---

You made a forecast about 1 kBq of barium-140 and a large excess of sulfate. Most people say "at once", for every schoolbook has the picture: barium and sulfate meet, and a white cloud falls. Now do the sum.

## Too dilute to fall {#sec:inv-too-dilute}

A solid can only form when the product of the two concentrations is larger than the solubility product. For barium sulfate this is $1.1 \times 10^{-10}$ (@law:sto-ksp and the table behind it).

::: example ex:inv-barium-that-stays (Does it fall?)
*The question.* In 10 mL of water there is 1 kBq of barium-140, and so $c = 2.6 \times 10^{-13}$ mol/L (@ex:inv-how-dilute). Sulfate is added until it stands at 0.01 mol/L. Does barium sulfate form?

*Guess first.* You have done this already.

*Work.* With this much sulfate the water can hold
$$ [\ce{Ba^{2+}}]_\mathrm{max} = \frac{\qty{1.1}{} \times 10^{-10}}{\qty{0.01}{}}\ \mathrm{mol/L} = \qty{1.1}{} \times 10^{-8}\ \mathrm{mol/L}. $$
This is the limit. Compare it with what is there: $1.1 \times 10^{-8} / 2.6 \times 10^{-13} \approx 40\,000$.

*Look back.* The water could hold forty thousand times as much barium and still be clear. Nothing falls, neither at once nor slowly. *Not at all.* Without the extra sulfate the limit is the root of the solubility product, $1.0 \times 10^{-5}$ mol/L, and the trace is forty million times below it.
:::

::: figure fig:inv-too-dilute {fig=p10-08-too-dilute-to-fall width=1}
The trace and the limit on one scale. Each step is a factor of ten. The upper bar shows where barium sulfate begins to fall in pure water, the middle one with 0.01 mol/L of sulfate. The point far below is 1 kBq of barium-140 in 10 mL.
:::

More sulfate does not save you. With a hundred times as much the limit would come down by a factor of a hundred, and it would still be four hundred times too high. And even if the limit were passed, a crystal needs a meeting of many ions in one place. The atoms of the trace are on average a fiftieth of a millimetre apart. This is more than forty thousand times the distance between two neighbours in a crystal. Two of them may meet by chance, but not many at one time.

::: misconception mis:inv-not-there (What does not precipitate is not there)
"I have added sulfate, and nothing has come down. So there is no barium in the water."

This is right for a beaker at school, for there the amounts are far above the limit. @fig:inv-too-dilute shows how far below the limit a trace can lie. A clear solution says only: *there is less than the limit.* The counter, held to the same clear water, hears a thousand barium atoms in each second (@sec:inv-too-dilute).
:::

## The hand {#sec:inv-carrier}

What now? The trace is too small to make a crystal. So let somebody else make the crystal, and let the trace go along. Suppose that 20 mg of plain barium are in the same water too. This is a speck that a balance feels well, and it does not decay. And suppose that there is more sulfate than all the barium can use.

There are $8.8 \times 10^{19}$ plain barium ions and $1.6 \times 10^{9}$ active ones, fifty thousand million to one. The limit is passed a million times, and now the white cloud falls. Which ions does the crystal choose? *It cannot choose.* An active barium ion is a barium ion. It has the same charge and the same size, and sulfate holds it equally well. Whatever share of the plain ions goes into the solid, the same share of the active ions goes with them.

::: figure fig:inv-crowd {fig=p10-08-a-crowd-takes-it-along width=1 interactive=a-crowd-takes-it-along}
The marked ion and the crowd. On the left the marked ions are by themselves in the water, and nothing grows. On the right plain ions of the same element are there too. A crystal grows, and the marked ones sit in it like all the others.
:::

::: definition def:inv-carrier (Carrier) {lean="none: a definition, with nothing to prove"}
A **carrier of a trace** is a weighable amount of the plain element, or of a near relative, that is put into a solution so that the trace takes part in the same chemistry as the crowd.
:::

The carrier does three jobs at one time. It passes the limit. It takes the seats on the glass (@sec:inv-helps). And it can be weighed, so it tells you how much was lost on the way. This third gift is worth a small sum.

::: example ex:inv-with-carrier (What the balance knows about the trace)
*The question.* Into a solution with a trace go 20 mg of plain barium. After the solid has been collected, washed and dried it holds 15 mg of barium. The counter shows 900 counts per minute from it. How many counts were there at the beginning?

*Guess first.* More than 900 or fewer?

*Work.* The share of the plain barium that arrived is $15/20 = 0.75$. The active barium has gone the same way, so its share is the same. The beginning was
$$ \frac{900\ \mathrm{min^{-1}}}{\qty{0.75}{}} = 1200\ \mathrm{min^{-1}}. $$

*Look back.* A quarter was lost, on the filter, in the washing water, on the glass. We do not know where, and we do not need to. *The balance has seen a loss that the counter could never have told from a weak sample.* Chemists call the 75 percent the chemical yield.
:::

## The same element, or a relative {#sec:inv-relative}

The carrier need not be the same element. It is enough that the crystal takes the trace in. Volume A1 has a name for ions that travel in a solid where they do not belong: coprecipitation (@def:grv-coprecipitation). There it is a nuisance, because it makes a mass too large. Here it is a gift.

This is how radium was found. In a ton of the raw material there are a few tenths of a gram of it. No crystal of a pure radium salt grows from this. But radium stands below barium in the Periodic Table, its ion has the same charge and is a little larger, and wherever barium goes, radium follows. It was "paired with barium", Marie Curie said in her lecture. At first, for a chemist, it was as if the substance were pure barium. Only the electrometer said that it was not [@curielecture1911].

The same thing has been studied since then with better tools. Radium goes into solid barium sulfate even when the water is far below the limit of radium sulfate itself. The two together make one mixed crystal, and the rule for the pure salt does not hold for it [@hunter2020].

::: figure fig:inv-same-or-relative {fig=p10-08-same-element-or-a-relative width=1}
Barium with barium, and radium with barium. On the left the crystal cannot tell the ions apart, and the shares are equal. On the right the guest is a little larger. It goes in, but with a share of its own.
:::

@fig:inv-same-or-relative shows a difference that made history twice. With the same element the shares are *equal*, in each step. With a relative they are only *similar*, and by many repeats one can pull the two apart. This is how the Curies got their radium away from the barium in the end (@sec:irb-the-work).

<!-- chb:allow W002 the words of the paper of 1939 in quotation marks -->
In December 1938 Otto Hahn and Fritz Strassmann had a new activity from uranium that had met neutrons. "Barium was of course always used as a carrier", they write, and they took the new thing for radium. Then they made the old test. They tried to pull it away from the barium. With true radium it worked. With the new activity it did not, for it was spread evenly over all portions [@hahnstrassmann1939]. An equal share in each portion means the *same element*. It was barium, and uranium had split (@sec:irb-fragments).

::: remark rem:inv-cannot-part
**When the hand never lets go.** What the same element has brought together no chemistry can part again. In 1911 Rutherford asked the young George de Hevesy to separate radium D from "all that lead". He tried for almost two years and failed, since radium D *is* lead, a kind that decays (@sec:sto-paint). From this failure came the tracer, and Chapter 9 is about it [@hevesy1944].
:::

## The price {#sec:inv-price}

::: figure fig:inv-price {fig=p10-08-price-of-a-carrier width=1}
What a carrier gives and what it takes. The activity stays the same, and the mass around it grows by a factor of fifty thousand million.
:::

By itself the 1 kBq of barium-140 weighs 0.37 pg. In one gram of the pure nuclide there would be $2.7 \times 10^{15}$ decays per second. With 20 mg of carrier the same thousand decays sit in 20 mg, and one gram of this metal has $5 \times 10^{4}$. For a white powder under a counter this is no harm. But think of a use in which the *places are few*. A medicine that has to find a few places on a cell, or a protein that takes up one ion, sees fifty thousand million plain ions for each active one. The plain ones take the places, and the active one finds the door shut. In such a case a carrier spoils everything, and the chemist writes "without carrier" on the label.

::: misconception mis:inv-more-activity (A carrier makes more activity)
"After the carrier was added, the activity was in the solid, and before there was none in the solid. So the carrier has made it active."

Look at @fig:inv-price. The number of decays per second is the same before and after. The carrier has brought no active atom along, and it has changed no nucleus. It has only led the active atoms from the water into the solid. What has fallen is the activity *of each gram* (@sec:inv-price).
:::

::: check chk:inv-falls
@fig:inv-check-falls has four mixtures, A to D. In each there is a trace of barium-140 with 1 kBq in 10 mL.

1. In which of them does a solid form?
2. In which of them is the active barium in the solid?
3. For mixture D: does the solid show that a trace goes with *every* solid?
:::

::: figure fig:inv-check-falls {fig=p10-08-check-falls-or-stays width=1}
For @chk:inv-falls. Four mixtures.
:::
