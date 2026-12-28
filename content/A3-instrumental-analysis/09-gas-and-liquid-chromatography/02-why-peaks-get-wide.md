---
title: Why Peaks Get Wide
---

The drop goes into the column in a second or two. What comes out takes ten or twenty. All these molecules are of *one* kind. So who made them quarrel?

## Ten molecules of one kind {#sec:clm-ten}

::: figure fig:clm-ten {fig=a3-09-ten-molecules-late width=1}
Ten molecules of one substance and their ten times, a model with chance from a computer. Below them stands the hill that a hundred thousand of them make.
:::

Look at the ten marks in @fig:clm-ten. On average they need five minutes. But no molecule knows the average. One of them had a few long stops, and another one was lucky. A peak is the picture of this luck.

You have met it as the row of cups in Chapter 8. There each step was a toss of a coin, and the crowd spread as the root of the number of steps. A real column has no cups. But we can ask a sly question: a row of *how many* cups would give a hill of just this width?

::: definition def:clm-theoretical-plate (Theoretical plate) {lean="none: a definition, with nothing to prove"}
A **theoretical plate** is one step of an imagined row of equal steps that would give the same peak as the column. The number of these steps is the **plate number** $N$. For a peak at the time $t_\mathrm{R}$ with the standard deviation $\sigma$ it is $N = (t_\mathrm{R}/\sigma)^2$.
:::

The word comes from the tall towers in which liquids are parted by boiling. They have real plates. You will find none in a column, however long you look. A plate here is a way to count.

::: law law:clm-plates (Plates from a peak) {evidence=lab:clm-four-standards lean="none: a rule for a peak with the shape of the normal curve, derived below"}
For a peak that has the shape of the normal curve
$$ N = \qty{5.54}{} \left(\frac{t_\mathrm{R}}{w_{1/2}}\right)^{2} = 16 \left(\frac{t_\mathrm{R}}{w}\right)^{2} . $$ {#eq:clm-plates}
A peak with a tail breaks the condition, and then the two forms give two answers.
:::

::: derivation der:clm-half-height (Where 5.54 and 16 come from) {lean="none: two widths of the normal curve"}
The hill is $h\,\mathrm{e}^{-x^2/2\sigma^2}$, where $x$ counts from its top. It has half its height where $\mathrm{e}^{-x^2/2\sigma^2} = 1/2$, that is at $x = \pm\,\sigma\sqrt{2\ln 2}$. So
$$ w_{1/2} = 2\sqrt{2 \ln 2}\;\sigma = \qty{2.355}{}\,\sigma , \qquad \left(\frac{t_\mathrm{R}}{\sigma}\right)^{2} = 8\ln 2 \left(\frac{t_\mathrm{R}}{w_{1/2}}\right)^{2} , $$
and $8 \ln 2 = 5.545$, which people write as 5.54. The straight lines along the flanks meet the base at $x = \pm 2\sigma$. (You can show it in @exr:clm-flanks.) So $w = 4\sigma$, and $4^2 = 16$.
:::

::: example ex:clm-furan (A real peak)
*An open record shows a peak of one furan, a compound with a small ring, at 4.928 minutes, and it is 0.0907 minutes wide at half its height [@fischer2023]. How many plates has this column?*

*Solution.* The time is 54.33 times the width, and $5.54 \times 54.33^2 = 16{,}354$. So the column works like a row of about 16,000 steps.

*Check.* How sure is that? The detector wrote a number every 0.64 seconds, which is 0.011 minutes. So the width is good to about 0.002 minutes. With 0.0928 instead of 0.0907 one gets 15,600, and with 0.0886 it is 17,100. A row of five digits would be a joke.
:::

Sixteen thousand steps in less than five minutes! Nobody can shake that many cups. The length of a tube divided by its plate number is called the *height of a plate*, $H$. For a tube of 150 mm with this plate number it would be 0.009 mm. What sets it is a story for Volume A4.

## Three reasons {#sec:clm-three-reasons}

Luck needs an occasion. In a column there are three.

::: figure fig:clm-paths {fig=a3-09-many-paths width=1}
Many ways. Three molecules start together and go round the grains on three ways of different length.
:::

*Many ways.* Between the grains there is not one road but thousands (@fig:clm-paths). One molecule finds a short cut, and another one goes round every corner. How can one make the ways more equal? With small grains of one size, packed well. Then each molecule changes its road so often that short and long pieces even out.

::: figure fig:clm-wander {fig=a3-09-wander-and-stand width=1}
Wandering. A narrow band, and the same band after a long pause of the pump. Nobody pushed.
:::

*Wandering.* Molecules in a liquid or a gas are never still. They wander in all directions, also forwards and backwards along the tube, as in @fig:clm-wander. The longer you wait, the wider the band.

::: example ex:clm-pause (A break for lunch)
*The scatter from wandering is $\sqrt{2Dt}$. In water a small molecule has $D$ of about $1 \times 10^{-9}$ m²/s, and in a gas about ten thousand times as much. How far does a band spread during five minutes, and how far during a break of one hour?*

*Solution.* Five minutes in the liquid give $\sqrt{2 \times 10^{-9} \times 300} = 7.7 \times 10^{-4}$ m, which is 0.8 mm. An hour gives 2.7 mm. In a gas a single minute gives $\sqrt{2 \times 10^{-5} \times 60} = 0.035$ m, and that is 35 mm.

*Check.* Twelve times the time gives $\sqrt{12} = 3.5$ times the scatter, and $3.5 \times 0.77 = 2.7$. So a liquid column forgives a break. A gas column does not.
:::

::: figure fig:clm-slow {fig=a3-09-slow-to-let-go width=1}
Slow changes. The molecules in the stream have run ahead, and those in the grain have not yet let go.
:::

*Slow to let go.* A molecule has to find its way out of a grain before it can go on. Meanwhile the others are swept away (@fig:clm-slow). When the pump runs slowly, those who stay behind can catch up in time. When it runs fast, the band is torn apart. Small grains help again, because the way out is short.

## Too slow, too fast, about right {#sec:clm-speed}

Now you can answer the question that every beginner asks: should the pump run slowly or fast?

| What makes the peak wide | A slower pump | A faster pump | Smaller grains |
| ------------ | ------------ | ------------ | ------------ |
| many ways | no large change | no large change | better |
| wandering | worse | better | no large change |
| slow to let go | better | worse | better |

::: figure fig:clm-speeds {fig=a3-09-slow-right-fast width=1}
One pair of peaks at three speeds, a model. The times are drawn as parts of the time of the first peak, so that you can compare the widths.
:::

One reason asks for speed and another one for patience. So somewhere between them lies a best speed, as in the middle row of @fig:clm-speeds. Where it lies depends on the grains and on the mobile phase, and Volume A4 has its curve.

Then why not take the finest powder there is? Somebody has to push.

::: figure fig:clm-grains {fig=a3-09-grains-large-and-small width=1}
Large and small grains in the same tube. The ways round the small ones are shorter and narrower, and the pump has to push four times as hard.
:::

Grains of half the size need four times the pressure for the same flow [@harveyac21]. In columns for liquids the grains are often smaller than a hundredth of a millimetre, and the pressure goes up to about 600 times that of the air [@wikipediahplc2026]. This price will come back in the next section.

::: figure fig:clm-check-wide {fig=a3-09-check-why-wide width=1}
Three chromatograms of the same mixture on a bad day, a model, for @chk:clm-wide.
:::

::: check chk:clm-wide
1. @fig:clm-check-wide has three columns with a problem: the pump is far too slow, the pump is far too fast, or there is a hole in the filling, so that a part of the stream takes a short cut. Which is which?
2. A peak comes at 8.0 minutes and has a width of 0.32 minutes at the foot. How large is $N$?
3. A pump stops for ten minutes in the middle of a run, and then it goes on. In which of the two is the damage larger, with a gas or with a liquid?
4. Two substances come at 4 and 8 minutes from the same column with 10,000 plates. Which peak is wider, and by how much?
:::
