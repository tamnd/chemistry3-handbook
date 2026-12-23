---
title: The trumpet
---

At the start you made a guess. Which laboratories differ more in percent: those that look for 0.07 mg of cadmium in a kilogram of chocolate, or those that look for 130 mg of iodine in a kilogram of tablets? Most people say cadmium, because there is so little of it. This is a good reason. People who have seen thousands of trials say the same, and they have a formula for it.

William Horwitz worked for the Food and Drug Administration of the United States. In the 1970s he and his colleagues put side by side the trials that they knew, first with medicines and then with foods, with traces of poisons and with much else [@horwitz2006, pages 1095 and 1096]. They wrote down two numbers for each: how much of the substance there was, and by how many percent the laboratories differed. The method hardly mattered, and the substance hardly mattered. The amount did.

::: model mod:man-horwitz (The rule of Horwitz)
Many laboratories measure the same thing by the same written method. Their single results scatter around their mean by about
$$ \frac{s_\mathrm{R}}{\text{mean}} = 2^{\,1 - \qty{0.5}{}\log_{10} C}\ \text{percent}, $$ {#eq:man-horwitz}
where $C$ is the mass fraction as a pure number: 1 for a pure substance, $10^{-6}$ for 1 mg in 1 kg.

*What it is.* A curve through the results of many trials. No law of nature is behind it, and nobody has derived the exponent. A trial with half or with twice this scatter is still counted as ordinary [@horwitz2006, pages 1096 and 1097].

*Where it fails.* When the method itself says what is measured, such as "what is lost in the oven at 105 °C". And close to the smallest amount that the instruments can see.
:::

::: example ex:man-horwitz (Four amounts)
How far do good laboratories differ, by the rule?

*A pure substance*, $C = 1$. The logarithm is 0, and the rule gives $2^1 = 2$ percent.

*One percent*, $C = 10^{-2}$. The logarithm is $-2$, and $2^{1+1} = 4$ percent.

*One milligram in a kilogram*, $C = 10^{-6}$. We get $2^{1+3} = 16$ percent.

*One microgram in a kilogram*, $C = 10^{-9}$. We get $2^{1 + 4.5} = 45$ percent.

Does it make sense? The amount fell by a factor of a billion, and the scatter grew by a factor of 23. Each time the amount falls by a factor of 100, the exponent grows by 1, and the scatter doubles. This sentence is all that you need to remember, together with the 2 percent at the start.
:::

@fig:man-trumpet shows the rule for all amounts at once.

::: figure fig:man-trumpet {fig=f3-11-trumpet width=1 interactive=trumpet}
The rule of Horwitz, above and below the true value. At the left end is a pure substance, and each step to the right has ten times less of the substance. The curve is one $s_\mathrm{R}$ away from the middle. The dots are the two trials of this chapter, each without its far laboratory. Computed from [@horwitz2006, page 1096], [@phillips2016, Table 2] and [@barber2020, Table 2-2].
:::

The rule is often drawn like this, and you see why chemists call it the *trumpet* or the horn. Move the amount from one end to the other. In the middle of the trumpet are the vitamins in a tablet and the additives in a drink. Far out on the right are the poisons that a law forbids above some micrograms in a kilogram. There a report of 10 may come from a sample with 7 or with 15, and nobody has made a mistake.

## A straight line on the right paper {#sec:man-trumpet-line}

A quantity that doubles for each factor of 100 is a power. We write @eq:man-horwitz once more, with $10^{\log_{10} C} = C$ and $\log_{10}2 = 0.301$:
$$ 2^{\,1-\qty{0.5}{}\log_{10} C} = 2\times 2^{-\qty{0.5}{}\log_{10}C} = 2\,C^{-\qty{0.5}{}\times \qty{0.301}{}} = 2\,C^{-\qty{0.15}{}}. $$
On axes with logarithms on both sides a power is a straight line, and its exponent is the slope. @fig:man-trumpet-on-logs has the line and the points of four trials.

::: figure fig:man-trumpet-on-logs {fig=f3-11-trumpet-on-logs width=0.95}
The same rule on axes with powers of ten. The grey zone goes from half of the rule to twice the rule. The dots are trials from the two reports, without the laboratories that lie far off. Computed from [@horwitz2006], [@phillips2016] and [@barber2020].
:::

The exponent $-0.15$ is small, but it is not zero. Compare it with two simple guesses. If a laboratory made the same error in percent at each amount, the line would be level. If all scatter came from counting too few atoms, then an amount 100 times smaller would have 10 times the scatter in percent (@sec:sca-squares-add). The truth is between the two and much nearer to the level line. Nobody knows an easy reason for this slope.

@fig:man-examples-on-the-trumpet has four amounts from ordinary work.

::: figure fig:man-examples-on-the-trumpet {fig=f3-11-examples-on-the-trumpet width=1}
Four amounts, and what the rule expects. The bar is one $s_\mathrm{R}$ to each side of the true value, and all four true values are drawn at the same place. The amounts are round numbers, chosen for this picture.
:::

Take the four rows as a way to read reports. A report of 2.05 percent salt in butter and one of 1.95 say the same. So do reports of 7 and 13 µg/kg of a mould poison, though the second is nearly twice the first.

## Why less is harder {#sec:man-why-less}

Look for a needle in one straw, in a hundred straws and in ten thousand (@fig:man-why-less-is-harder). In the big heap you need more steps. You sort, you sieve, you go through it again. Each step can lose the needle, and each can bring in something that looks like one.

::: figure fig:man-why-less-is-harder {fig=f3-11-why-less-is-harder width=1}
One dark straw among 1, among 100 and among 10,000. The third square is only a corner of the heap.
:::

It is the same with a trace. To see 1 µg in a kilogram, a chemist first has to remove nearly all of the kilogram. Something of the trace gets lost on the way. A little of it also comes in, from the acid, from the flask or from the last sample, and the blank of @sec:tru-blank must be taken off. With a gram of the substance nobody would notice such amounts. How much is lost and how much comes in differs from laboratory to laboratory. So less substance means a larger share for the errors of the house.

::: pitfall pit:man-decimals-of-a-trace (Digits of a trace)
A report says "8.37 µg/kg". The rule says that another good laboratory may find 6 or 11. The last two digits are the digits of the instrument (@sec:tru-three-sizes). For the question "is it above 10?" they are worth nothing.
:::

## The guess, and the answer {#sec:man-the-guess}

Now the chocolate. @fig:man-twenty-laboratories shows the results of 20 laboratories. A last one, D019, reported 0.00, 0.06 and 0.06 mg/kg, and the data lab at the end of the chapter takes care of it.

::: figure fig:man-twenty-laboratories {fig=f3-11-twenty-laboratories-cadmium width=1}
Cadmium in one baking chocolate, 20 laboratories, up to three results each. The band is the certified value of NIST with its range for 95 percent, 0.0734 ± 0.0077 mg/kg. Data: [@barber2020, Table 2-2].
:::

::: example ex:man-cadmium (Which trial agrees better?)
We compare the percents, and the rule with each.

*Cadmium*, 0.07 mg/kg, so $C = 7\times10^{-8}$. The rule gives $2\times(7\times10^{-8})^{-0.15} = 24$ percent. From the table of the trial come $s_\mathrm{r} = 0.0032$, $s_\mathrm{L} = 0.0047$ and $s_\mathrm{R} = 0.0056$ mg/kg, all rounded at the end. The mean of the laboratories is 0.0704. That is 8.0 percent.

*Iodine*, 130 mg/kg, so $C = 1.3\times10^{-4}$. The rule gives 7.7 percent. The trial without L137 has $s_\mathrm{R} = 14.6$ mg/kg around a mean of 130, and that is 11 percent. With L137 it is 21 percent.

So the laboratories that look for nearly two thousand times less agree better. The guess of most readers fails, and the rule fails with it. For the cadmium it promises three times too much scatter.
:::

What went on here? The rule is a mean over all kinds of work. A substance can be easier than its amount, or harder. In the chocolate trial most laboratories went the same way: hot acid in a closed microwave oven, and then an instrument that counts the cadmium atoms by their mass [@barber2020, page 32]. Iodine can leave as a gas or stay on the glass, as you saw in @sec:man-what-a-house-brings. And in the trial with the tablets every laboratory used a method of its own. The rule was made for trials in which all follow the same one.

So take the rule for what it is: a first guess before you know anything else. If a trial does much worse than the rule, somebody should ask about the method. And if you have the $s_\mathrm{R}$ of the real method, forget the rule and use that.

::: check chk:the-trumpet
1. What does the rule give for salt in bread, 1 g in 100 g? And for 0.01 mg in 1 kg?
2. A new method for lead in water, 0.01 mg/L, has a scatter between laboratories of 3 percent. The inventor is proud. What do you ask?
3. The amount falls by a factor of 10. By which factor does the scatter grow?
4. A trial of the moisture of flour gives 5 times more scatter than the rule. Does this show bad laboratories?
:::
