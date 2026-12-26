---
title: One in Ninety
---

A marked molecule must be made, and for a carbon atom this is long and dear work. For each place you need another one. In this section nobody marks anything. The heavy atoms are there already.

## The spies who live here {#sec:kie-natural}

Of all carbon atoms 1.07 percent are carbon-13 [@nistisotopes2015]. That is one in 93. It is so in chalk, in wood and in you, up to small shifts. So a molecule with five carbon atoms carries a heavy one in about every nineteenth copy, and it can sit in each of the five places (@fig:kie-one-in-ninety).

::: figure fig:kie-one-in-ninety {fig=o3-08-one-in-ninety width=0.9}
Ninety-three carbon atoms, one of them carbon-13. It has no special colour in nature. A spectrometer sees only this one.
:::

::: definition def:kie-natural-abundance (Isotope effect at natural abundance) {lean="none: a definition, with nothing to prove"}
An **isotope effect at natural abundance** is measured on an ordinary compound. One compares how much of the heavy isotope each place has before the reaction and in what is left, or in the product.
:::

The spectrometer of choice is carbon NMR. It is blind to carbon-12. Each place of the molecule has its own line, and the area of the line says how much carbon-13 sits there. What looks like a weakness, a signal from one atom in ninety, is here the whole point: the machine reads the heavy atoms, one place at a time.

## How large can it be? {#sec:kie-carbon-size}

From carbon-12 to carbon-13 the mass grows by 8 percent, while from hydrogen to deuterium it doubles. The masses move a C−C stretch only from 1,000 to 981 cm⁻¹. With @eq:kie-zero-point the largest effect is 1.048 at 25 °C. Most measured ones lie between 0.98 and 1.10 [@kwan2017].

So a place where a bond is being made or broken has an effect of 1.02 to 1.05, and a place where nothing happens has 1.00. To tell the two apart you must measure a ratio within a few parts in a thousand. A spectrometer can hardly do that in one shot. But there is a way to make the effect larger.

## The rest gets richer {#sec:kie-rest}

Let the reaction run. The light molecules are a bit faster, so they leave a bit earlier, and the heavy ones stay behind. In what is left, the share of heavy ones grows. It grows slowly at first, and at the end, when nearly all is gone, it grows fast (@fig:kie-rest).

::: figure fig:kie-rest {fig=o3-08-the-rest-gets-richer width=0.95 interactive=kie-run-to-the-end}
How much richer in the heavy isotope the rest is, against the part that has reacted, for effects of 1.022, 1.019 and 1.001. In the digital book you run the reaction and look at the last molecules.
:::

::: law law:kie-what-is-left (What is left gets richer) {lean="none: a short computation with two first-order rates"}
A compound with a rare heavy isotope reacts with the isotope effect $\mathrm{KIE}$. When the part $f$ has reacted, the ratio $R$ of heavy to light in the rest is
$$\frac{R}{R_0} = (1 - f)^{\,1/\mathrm{KIE}\; -\; 1},$$ {#eq:kie-what-is-left}
where $R_0$ is the ratio at the start.
:::

::: derivation der:kie-what-is-left
*Two clocks.* Both kinds of molecules meet the same partners at the same time. So in each short time the light ones lose a part $k_\mathrm{L}\,x$ of what they have, and the heavy ones a part $k_\mathrm{S}\,x$, with the same $x$ for both. Then $\ln(L/L_0) = -k_\mathrm{L}X$ and $\ln(S/S_0) = -k_\mathrm{S}X$, where $X$ is the sum of all the $x$. The letters $L$ and $S$ are the amounts of the light and the heavy ones.

*Take the time out.* Divide the two: $\ln(S/S_0) = \dfrac{k_\mathrm{S}}{k_\mathrm{L}}\ln(L/L_0) = \dfrac{1}{\mathrm{KIE}}\ln(L/L_0)$. It does not matter how the partner was used up, or how long it took.

*Use that the heavy one is rare.* Nearly all molecules are light, so $L/L_0 = 1 - f$. Then
$$\frac{R}{R_0} = \frac{S/S_0}{L/L_0} = (1 - f)^{1/\mathrm{KIE}}\,(1 - f)^{-1}.$$

*Test.* With $\mathrm{KIE} = 1$ the rest never changes. With $f = 0$ nothing has happened, and the ratio is 1.
:::

::: example ex:kie-ninety-eight
**The last two percent.** *A reaction is stopped when 98 percent have reacted. How much richer is the rest at a place with an effect of 1.022? With 1.019? With 1.001?*

*Solution.* For 1.022 the exponent is $1/1.022 - 1 = -0.0215$, and $0.02^{-0.0215} = e^{0.0215 \times 3.91} = 1.088$. The rest is 8.8 percent richer. With 1.019 it is 7.6 percent, and with 1.001 it is 0.4 percent.

*Check.* At half way, $f = 0.5$, the first number would be only 1.5 percent. The effect did not change. We let it act for longer.
:::

An effect of 2 percent has become a difference of 9 percent in the area of a line, and this can be seen. The factor is $\ln[1/(1 - f)]$, which is 3.9 at 98 percent. It makes the error smaller by the same factor.

One needs a line to compare with, because no two spectra have the same height. So one takes a carbon atom of the same molecule where nothing happens, for example a methyl group far from the place, and sets its line to the same area in both spectra.

## Isoprene, carbon by carbon {#sec:kie-isoprene}

*Isoprene* is a small molecule with five carbon atoms and two double bonds. It catches fire at the smallest spark, and it may cause cancer. *Maleic anhydride* burns the skin and the eyes, and its dust can cause asthma [@pubchem2026]. We use both only on paper. Together they make a ring of six: the two *ends* of isoprene, C1 and C4, each make a new bond to maleic anhydride.

A group at Harvard measured the effects at 25 °C in an ordinary sample [@kwan2017]. The numbers are relative to the methyl group.

::: figure fig:kie-carbon {fig=o3-08-carbon-by-carbon width=1}
Isoprene with the measured effect at each carbon atom, and the two carbon atoms of maleic anhydride that take part. No number is given for C2, which has no hydrogen atom.
:::

Both ends have an effect in each of the four runs, 1.019 to 1.023 at C1 and 1.017 to 1.020 at C4. C3, which sits between them, has 0.998 to 1.002. So on the pass something happens at C1 *and* at C4.

## One step or two? {#sec:kie-one-or-two}

Chemists argued for a long time how such a ring closes. In *one step* both new bonds are half made on the pass. In *two steps* one bond is made first, on a high pass, and the other one follows quickly. Write down what each story foretells for the ends, before you look at @fig:kie-steps.

::: figure fig:kie-steps {fig=o3-08-one-step-or-two-steps width=1}
What each mechanism foretells for C1, C3 and C4, and what was found.
:::

With two steps only one end is busy on the slow pass, and the other end would show 1.00. This does not agree with the measurement. With one step both ends are busy, and both show. The authors write that their numbers "strongly support the canonical view of a concerted cycloaddition" [@kwan2017]. In our words: the bonds are made together.

But perhaps not equally far. C1 has a bit more than C4 in three of the four runs. The difference is about 0.004, and the error of each number is 0.002 to 0.005, so be careful. A computation with quantum mechanics has the same order, 1.023 and 1.018. This is a hint that the bond at C1 is a bit more ready on the pass.

No other method of this volume can say that much about two bonds that are made in the same instant. And nobody had to mark a molecule.

::: check chk:kie-how-far
1. @fig:kie-check-how-far has the error of the effect against the part that has reacted, when each area has an error of 0.3 percent. Why does one not stop at half way?
2. Why does one not go to 99.99 percent?
3. Which carbon atom do you take as the line to compare with, and why?
4. In a reaction one looks at the *product* after a few percent. Is the product richer or poorer in carbon-13 at a busy place?
:::

::: figure fig:kie-check-how-far {fig=o3-08-check-how-far-to-run width=0.85}
The error of the effect against the part that has reacted, for @chk:kie-how-far.
:::
