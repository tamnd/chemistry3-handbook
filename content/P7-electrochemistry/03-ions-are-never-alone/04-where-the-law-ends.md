---
title: Where the thin law ends
---

The limiting law has no idea what kind of ion it speaks about. $\ce{H+}$, $\ce{Na+}$, $\ce{K+}$: one charge is one charge. At 0.001 mol/kg the tables agree. At 0.1 they have 0.797 for hydrochloric acid, 0.779 for table salt and 0.735 for potassium nitrate [@hamer1972]. What did we leave out?

## An ion has a size {#sec:com-size}

We made the ion a point. But the centre of a chloride ion cannot come as near to a sodium ion as it likes. There is a shortest distance $a$, and the haze begins there. Then it is a little farther out, and it pays a little less.

How much farther? The cloud was as good as a charge on a ball at $\lambda_\mathrm{D}$. If the haze starts only at $a$, the ball moves out by $a$:
$$ \ln\gamma_\mathrm{B} = -z_\mathrm{B}^2\,\frac{r_\mathrm{c}}{2(\lambda_\mathrm{D} + a)}. $$ {#eq:com-two-lengths-size}
This looks like a guess, and it is exact inside the theory. @exr:com-no-size-in-it does the sum.

::: law law:com-with-size (The cloud of an ion with a size) {lean="none: a law of a model with one number to fit"}
For a salt in water with a shortest distance $a$ between the centres of its ions,
$$ \lg\gamma_\pm = -\frac{A\,|z_+z_-|\sqrt{I_m}}{1 + B a\sqrt{I_m}}, \qquad B = \qty{3.28}{nm^{-1}} \text{ at 25 °C}. $$ {#eq:com-with-size}
The product $Ba\sqrt{I_m}$ is the ratio $a/\lambda_\mathrm{D}$.
:::

The correction is a ratio of lengths again. If $a$ is a tenth of $\lambda_\mathrm{D}$, it takes a tenth from the exponent. So you can say, without any experiment, where the limiting law must fail: *where the cloud is not much larger than the ions.* With $a = \qty{0.5}{nm}$ this begins at some thousandths of a mole.

::: figure fig:com-add-a-size {fig=p7-03-add-a-size width=1}
The law with three sizes, against the root of the ionic strength. At the left edge all curves have the slope of the limiting law. The dots are hydrochloric acid, and the squares are potassium nitrate [@hamer1972].
:::

::: example ex:com-four-formulas (Four numbers for one acid)
What is $\gamma_\pm$ of hydrochloric acid at 0.10 mol/kg?

*Limiting law.* $\ln\gamma = -0.715/(2\times0.963) = -0.371$, so $\gamma = 0.690$.

*With a size of 0.50 nm.* $\ln\gamma = -0.715/(2\times1.463) = -0.244$, so $\gamma = 0.783$.

*Rule of Davies* (@eq:act-davies). $\lg\gamma = -0.509\,(0.316/1.316 - 0.030) = -0.107$, so $\gamma = 0.782$.

*Table.* 0.797 [@hamer1972]. The cell of the opening gives $\mathrm{e}^{-11.67/51.39} = 0.797$, too.

The law without a size is wrong by 13 percent. The two others are wrong by 2 percent.
:::

The rule of Davies is no stranger to us. Its first part has $1 + \sqrt{I}$ where we have $1 + Ba\sqrt{I_m}$. So it is our law with $a = 1/B = \qty{0.30}{nm}$, the same for every salt. Its second part is a straight line upwards that was found by trying.

## A size that is no size {#sec:com-size-moves}

Now turn the law round. A measured $\gamma$ gives $a$. If $a$ is the size of something, each row of a table must give the same $a$.

| $m$, mol/kg | $\ce{HCl}$, nm | $\ce{NaCl}$, nm | $\ce{KNO3}$, nm |
| --- | --- | --- | --- |
| 0.01 | 0.54 | 0.46 | 0.21 |
| 0.05 | 0.58 | 0.46 | 0.21 |
| 0.1 | 0.61 | 0.47 | 0.20 |
| 0.2 | 0.67 | 0.48 | 0.19 |
| 0.5 | 0.87 | 0.50 | 0.16 |

::: figure fig:com-size-that-moves {fig=p7-03-size-that-moves width=1}
The size $a$ from each row of three tables. For table salt it is nearly constant. For hydrochloric acid it grows, and for potassium nitrate it is too small. The grey line is the distance between the centres of potassium and fluoride in a crystal, 0.27 nm. Computed from [@hamer1972].
:::

Table salt is a model student. Its 0.47 nm is larger than the 0.28 nm between $\ce{Na+}$ and $\ce{Cl-}$ in a crystal. That makes sense, because a layer of water can stand between the two. Hydrochloric acid does not behave. Its $a$ grows as the acid gets stronger, and no ion grows because you add more of it.

Potassium nitrate is the clearest example of the three. It asks for 0.20 nm. But potassium and fluoride, a smaller partner than nitrate, have their centres 0.27 nm apart when they touch [@wikipediaionicradius2026]. Two ions cannot be closer than touching. So 0.20 nm is not a distance. It is the place where the formula hides something that it does not know. Its ions stay close together more often than the smooth haze allows, and a too small $a$ is the only knob for that.

*A number that you fit always comes out. That it comes out is no sign that it means what its name says.* Keep this sentence for the rest of the book. You will fit many numbers.

## Which one do you take? {#sec:com-which-one}

::: figure fig:com-four-formulas {fig=p7-03-four-formulas width=1}
How far three formulas are from the table of hydrochloric acid, in percent. The grey band is 1 percent. The fourth curve has an $a$ that is fitted to this acid, 0.60 nm. Computed from [@hamer1972].
:::

In @fig:com-four-formulas each formula leaves the band at another place, and none of them stays in it for ever. For three salts the band ends here:

| Formula | $\ce{HCl}$ | $\ce{NaCl}$ | $\ce{KNO3}$ |
| ------------------------ | ------------ | ------------ | ------------ |
| limiting law | 0.005 | 0.006 | 0.013 |
| size of 0.50 nm for all | 0.06 | 0.7 | 0.011 |
| Davies | 0.035 | 0.14 | 0.015 |
| own size, fitted up to 0.1 mol/kg | 0.15 (0.60 nm) | 0.39 (0.47 nm) | 0.22 (0.20 nm) |

The numbers are molalities at which the error passes 1 percent. @lab:com-three-salts lets you find them yourself. The table has a lesson for each row. The limiting law ends early for everybody. A rule that is made for all salts is good for some and bad for others, and you do not know beforehand for which. A size of its own helps every salt, and it costs you one measurement.

::: figure fig:com-which-formula-when {fig=p7-03-which-formula-when width=1}
A small guide. The question is not "what is my concentration", but "how thick is my cloud compared with an ion".
:::

Beyond half a mole the picture itself breaks. At 1 mol/kg the Debye length is 0.30 nm, one molecule of water. A haze that is thinner than an ion is not a haze. And $\gamma$ of many salts goes *up* again, because water gets scarce. A1 has that story in @sec:act-scarce, and Volume P11 has the brines. Nothing in the pull and the heat of this chapter can turn the curve.

::: check chk:where-it-ends
1. At which ionic strength is $\lambda_\mathrm{D}$ as large as 0.50 nm? What does the law with a size do to the exponent there?
2. Somebody reports $a = \qty{0.05}{nm}$ for a salt. Is the measurement wrong? What would you look for?
3. You need $\gamma$ of a single charge at 0.0005 mol/kg, at 0.05 mol/kg and at 2 mol/kg. Which tool do you take in each case?
4. The rule of Davies is right for table salt at 0.10 mol/kg to 0.3 percent, and for potassium nitrate it is wrong by 6 percent. What does this say about an estimate for a salt without a table?
:::
