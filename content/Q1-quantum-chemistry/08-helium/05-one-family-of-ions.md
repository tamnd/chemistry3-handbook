---
title: One family of ions
---

Two electrons do not need two protons. They can sit at three, at four, or at twenty. The atoms and ions H⁻, He, Li⁺, Be²⁺, B³⁺ and so on differ in one number of @eq:hli-energy, and nothing else in the equation changes. So one calculation serves them all, and nature gives us a whole row to test it.

## One formula for nine prices {#sec:hli-row}

What does it cost to take *one* of the two electrons away? Before, the pair has the energy $-(Z - \tfrac5{16})^2$. After it, one electron is left at the nucleus, with $-\tfrac12Z^2$, and here the formula is exact. The price is the difference:
$$ I = \left(Z - \tfrac5{16}\right)^2 - \tfrac12Z^2 \text{ hartree.} $$ {#eq:hli-row}

::: example ex:hli-row-of-ions (From helium to calcium)
*For C⁴⁺,* $Z = 6$: $5.6875^2 - 18 = 14.348$ hartree, or 390.42 eV. The table has 392.09 eV.

Here are all nine [@kramida2024]:

| Ion | $Z$ | Table, eV | Formula, eV | Table minus formula, eV |
| --- | ---: | ---: | ---: | ---: |
| He | 2 | 24.587 | 23.07 | 1.52 |
| Li⁺ | 3 | 75.640 | 74.09 | 1.55 |
| Be²⁺ | 4 | 153.896 | 152.32 | 1.58 |
| B³⁺ | 5 | 259.374 | 257.76 | 1.61 |
| C⁴⁺ | 6 | 392.091 | 390.42 | 1.67 |
| N⁵⁺ | 7 | 552.067 | 550.29 | 1.78 |
| O⁶⁺ | 8 | 739.327 | 737.36 | 1.96 |
| Ne⁸⁺ | 10 | 1195.808 | 1193.16 | 2.65 |
| Ca¹⁸⁺ | 20 | 5128.858 | 5104.79 | 24.07 |
:::

::: figure fig:hli-ions-of-two {fig=q1-08-ions-of-two width=0.9}
What the first electron costs, for nine nuclei with two electrons. Dots: the table [@kramida2024]. Line: @eq:hli-row. At this size you see no difference.
:::

The price grows by a factor of 200, and the formula follows it with a pencil and one fraction. Now look at the last column (@fig:hli-rest-of-the-formula). From helium to carbon the error stays near 1.6 eV. Why does it not grow with the price?

::: figure fig:hli-rest-of-the-formula {fig=q1-08-rest-of-the-formula width=0.9}
Table minus formula, enlarged. The rest is nearly flat and then rises. The axis of the charge goes in factors of two.
:::

Make the nucleus stronger. The cloud shrinks as $1/Z$, the push between the electrons grows as $Z$, but the pull grows as $Z^2$. So the push matters less and less beside the pull. What the electrons gain by avoiding each other is the push at work a second time: they move aside, by about $1/Z$ of the size of the cloud, against a push that grows as $Z$. The two factors cancel, and a fixed amount of energy is left. (Chapter 9 makes this precise.)

And at calcium the rest is 24 eV. This has nothing to do with the pair. Take the ion Ca¹⁹⁺, which has *one* electron and no push at all. Its price is 5469.9 eV, and the formula $\tfrac12Z^2$ gives 5442.3 eV. Here, too, about 28 eV are missing. An electron near 20 protons is fast, about one seventh of the speed of light. The wave equation of this book does not know relativity, and this is the bill. Chapter 5 finds the first sign of it in hydrogen.

Of the nine prices only the one of helium is measured. The table prints the other eight in brackets, because a complete theory gave them, with relativity and with the moving nucleus. So for these eight we compare our simple theory with a much better one.

## The light end of the row {#sec:hli-light-end}

Go the other way. For $Z = 1$ @eq:hli-row gives $-0.74$ eV. A negative price: the electron leaves by itself, as we saw in @ex:hli-hydride. But add the rest of 1.52 eV from the first line of the table, as if H⁻ were a helium with a small nucleus. Then the price is $+0.78$ eV. The measured one is 0.754. Two electrons gain about the same by avoiding each other, whether the nucleus has one proton or six. Only for H⁻ this gain is larger than the whole price.

How small can a nucleus be and still hold two electrons? Nature has no nucleus with 0.95 of a proton, but the equation takes any number. One cloud with one size needs $Z = 1.067$ (@exr:hli-critical-charge). With 22 terms we found that the second electron holds down to about 0.91. So nature's lightest nucleus lies between the two. H⁻ exists, and only because the electrons avoid each other.

You have seen its light today, if the sun was out. The outer gas of the sun is mostly hydrogen, at about 6300 K, and a few of its atoms carry a second electron. Rupert Wildt suggested in 1939 that they make this gas opaque [@bhatia2020]. Light with more than 0.754 eV sets the second electron free. That is light with less than 1644 nm, and so all the light that we see is among it. @fig:hli-hydride-in-the-sun has the curve.

::: figure fig:hli-hydride-in-the-sun {fig=q1-08-hydride-in-the-sun width=0.95}
How strongly H⁻ takes light in, against the wavelength. Computed with the simple formula for a loosely held electron that Bhatia and Pesnell print [@bhatia2020]. The highest point is near 820 nm, and beyond 1644 nm the photon is too small.
:::

An ordinary hydrogen atom could not do it. Its electron needs 10.2 eV at least, and that is far in the ultraviolet. So the light of the day comes to you from the depth at which the gas gets thin enough in H⁻ to let it go.

::: check chk:hli-family
1. Use @eq:hli-row for F⁷⁺ with $Z = 9$. What do you add to the result before you believe it?
2. Why is the *relative* error of the formula smaller for C⁴⁺ than for helium?
3. For which of the nine ions is the push between the electrons strongest, in eV? For which one does it matter least?
4. Light of 2000 nm falls on H⁻. What happens to the second electron?
:::
