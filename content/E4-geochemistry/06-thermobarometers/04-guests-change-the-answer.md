---
title: Guests Change the Answer
---

## A garnet is a crowd {#sec:gba-garnet-is-a-crowd}

Nobody finds pure grossular in a rock that began as mud. There is far more iron than calcium about, and the garnet takes what it can get. In our rock, of every hundred large seats 76 hold iron, 14 hold magnesium and 10 hold calcium. The feldspar is mixed too. It has sodium and silicon in some of the places where anorthite has calcium and aluminium.

So nothing in @eq:gba-shrink is pure, except kyanite and quartz. Does this matter? Think of a chair for three friends who will only sit down together. In a full hall they rarely find three free chairs side by side. A little calcium spread thinly in a garnet is in a comfortable state, because there are so many ways to spread it. It costs less energy to make such a garnet than to make a pure one. Then a smaller pressure is enough.

For this we need the activity (@def:mix-activity). A mineral has the activity 1 when it is pure, and less when it is thinned out by guests.

## Why the third power? {#sec:gba-third-power}

One formula of garnet has *three* large seats. Let $X$ be the share of all large seats that hold calcium. In our rock $X = 0.10$.

Pick three seats at random. The chance that the first holds calcium is $X$. For all three together it is $X \cdot X \cdot X$. If the guests are spread by pure chance and all neighbours are equally welcome, this product is the activity of grossular:
$$ a_\text{grossular} = X^3. $$ {#eq:gba-cube}
You met the same idea in @sec:mix-solids. Here $0.10^3 = 0.001$. One seat in ten holds calcium, and the activity is one in a thousand.

::: figure fig:gba-third-power {fig=e4-06-third-power width=1}
The activity of grossular in an ideal mixture. Twice the calcium gives eight times the activity.
:::

What about the others? Kyanite and quartz stay nearly pure, because hardly any guest fits into them. Their activity is 1, and it does not matter if the rock has much quartz or a single grain. The feldspar needs more care. It costs energy to mix its sodium part with its calcium part, so its activity is not equal to its share. We take the activity of anorthite as given, 0.30. A real study computes it with an activity coefficient (@def:mix-activity-coefficient).

Now build the constant of @eq:gba-shrink. Products go on top, and the numbers in front become powers:
$$ K = \frac{a_\text{grossular} \cdot a_\text{kyanite}^2 \cdot a_\text{quartz}}{a_\text{anorthite}^3} = \left(\frac{X}{a_\text{anorthite}}\right)^3. $$ {#eq:gba-k}
Two powers of three fall together, and what remains is a ratio: calcium in the garnet over calcium in the feldspar. *That* is what the gauge reads.

## The real garnet {#sec:gba-real}

::: example ex:gba-real-garnet (The pressure of our rock)
The garnet has calcium in 0.10 of its large seats, the anorthite has the activity 0.30, and the temperature is 650 °C. What was the pressure?

*The constant.* $K = (0.10/0.30)^3 = 0.0370$ and $\ln K = -3.296$.

*Its energy.* $RT\ln K = 8.314 \times 923.15 \times (-3.296) = \qty{-25300}{J}$, which is −25.3 kJ.

*The pressure.* From @eq:gba-line and the 84.46 kJ of @sec:gba-price-at-one-bar
$$ P = -\frac{84.46 - 25.30}{-66.10} = \qty{0.895}{GPa}. $$

*What did the guests do?* Pure minerals would need 1.28 GPa. The guests took 0.38 GPa away, nearly a third. Whoever forgets them puts the rock 13 km too deep.

*A test.* The map in @fig:gba-three-fields has kyanite at 650 °C from 0.66 GPa on. Our rock has kyanite, and 0.90 is above 0.66. The two answers fit together, and they come from two different reactions.
:::

::: figure fig:gba-the-line-slides-down {fig=e4-06-the-line-slides-down interactive=the-line-slides-down width=1}
One reaction, five recipes. Each line holds for one share of calcium in the garnet, beside a feldspar with the activity 0.30. In the moving figure you mix the garnet and the feldspar yourself.
:::

@fig:gba-the-line-slides-down shows it for other garnets. The line goes down as a whole and keeps nearly its slope. From 0.05 to 0.10 the pressure climbs by 0.24 GPa, and from 0.10 to 0.20 by 0.24 again. Doubling always costs the same, because the logarithm counts factors. For a garnet with only a trace of calcium this is bad news. There a small mistake in measuring is a large factor.

::: check chk:gba-more-calcium
@fig:gba-check-more-calcium shows two rocks from one mountain.

1. Which one was under more pressure? Give a reason without computing.
2. Compute the difference. You need only $RT = \qty{7.68}{kJ}$ and 66.10 cm³, but not the 84.46 kJ. Why?
3. The rock T has twice as much garnet as S. Does this change your answer?
:::

::: figure fig:gba-check-more-calcium {fig=e4-06-check-more-calcium width=1}
For the check above.
:::

## Is the mixture ideal? {#sec:gba-really-ideal}

No. @eq:gba-cube is a first model. Calcium is a larger ion than iron and magnesium, so it bends the crystal around it, and neighbours notice. Real studies put a correction on it, with an activity coefficient that someone measured. Others grow garnets at a known pressure in the laboratory and look at what comes out.

For our purpose the simple model shows the way. But say so when you give the result: *with an ideal garnet*. The next section asks what a pressure is worth in kilometres, and how large the doubt is when we add up all these little words.
