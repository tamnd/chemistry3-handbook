---
title: What a Patent Buys
---

A magician earns his bread with a trick. If he shows how it works, everybody can do it, and he is poor. If he keeps it secret, he takes it to the grave. Is there a third way? There is one, and a magician cannot use it.

## A bargain {#sec:tar-bargain}

::: definition def:tar-patent (Patent) {lean="none: a definition, with nothing to prove"}
A **patent** is a bargain with the public. An inventor writes down openly how the invention works. In return the law lets him forbid all others to use it for some years, in one country.
:::

Three conditions belong to it almost everywhere: the thing is *new*, it is not obvious to a person who knows the trade, and it can be used in an industry. The rules of the world trade say that the protection lasts at least twenty years from the day on which it is asked for [@trips1994].

::: figure fig:tar-patent-as-a-trade {fig=t4-01-patent-as-a-trade width=1}
What the inventor gives, what he gets, and what happens after the last day.
:::

Look at the arrow that goes down on the right side of @fig:tar-patent-as-a-trade. It is the one that people forget. When the time is over, the text is still there, and anybody may do what it says. A secret has no last day. In 1910 a speaker in London called the patents of the dye firms "our best technical journal, albeit one in which much rubbish is printed" [@gardner1915, page 279].

A patent does *not* say that you may sell the thing. It says that others may not. You may still need the patent of a neighbour, or a permit.

And why not keep it secret? A firm tried it with a yellow dye called primuline. Three weeks after it came to the market, a German firm sold a similar colour [@gardner1915, page 278]. A chemist can buy your dye, take it apart and see what it is. A magician is lucky that nobody can buy his trick in a shop.

## Three stories about dates and borders {#sec:tar-dates}

*A mistake with a date.* Perkin had a patent in Britain from August 1856. His patent in France was not valid, because of a mistake with the date. So French makers were free to make his violet, and they did. It cost him the French buyers. Yet the French fashion made the violet known, and then the English printers wanted it from Perkin [@gardner1915, page 155].

*A country without a law.* Before 1877 no law for the whole of Germany protected an invention. A young firm there could use what was printed in London. Holland even gave its patent law up in 1869 [@gardner1915, page 272]. Is this theft or is it learning? The answer depended on which side of the border you had your works. When the German firms had inventions of their own, they asked for a law. The six largest of them took 948 patents in England between 1886 and 1900 [@gardner1915, page 198].

*A wall.* One patent protects one door. A firm with hundreds of patents can build a wall around a whole field, so that nobody else dares to go in, not even with a new idea. Some patents were written to mislead those who read them (@sec:dye-what-a-plan). Then the bargain is broken: the public pays, and it does not learn.

So does a patent law help an industry to grow, or does it stop others? *The history of dyes has an example for each.* We do not know a clean test. Be careful with everybody who is sure.

## Each doubling makes it cheaper {#sec:tar-learning}

A patent gives time. What does a firm do with it? It learns. The first batch goes wrong. The tenth is good. After a thousand batches somebody has found out that the pump can stand lower, and that a tonne of steam a day goes through a wall.

In 1936 Theodore Wright looked at the building of airplanes, and he found a surprising order in it. *Each time the total number doubled, the cost fell by the same part.*

::: law law:tar-learning (Learning curve) {lean="none: a line fitted to records, no law of nature"}
If $C_1$ is the cost of the first unit and $n$ is the number of all units made so far, the cost of unit $n$ is often close to
$$ C_n = C_1\, n^{\log_2 r}. $$ {#eq:tar-learning}
Here $r$ is the *learning ratio*: the part of the cost that is left after each doubling.
:::

*Limits.* This is a fitted rule. It says nothing about the reason, and it can stop tomorrow. Researchers tested it with 62 products and found that it foretells costs well, about as well as a rule that uses only the calendar [@nagy2013]. When production grows by equal factors each year, the two rules cannot be told apart.

::: example ex:tar-learning (The hundredth tonne)
The first tonne of a product costs 100, in any money. The learning ratio is 0.8. What does the hundredth tonne cost?

*By steps:* the second tonne costs 80, the fourth 64, the eighth 51.2. After six doublings, at tonne 64, it is $100\times0.8^6 = 26.2$, and after seven, at tonne 128, it is 21.0. So the answer lies between them.

*By the formula:* $\log_2 0.8 = -0.322$. Then $100\times100^{-0.322} = 100\times10^{-0.644} = 22.7$.

*Look back.* 22.7 is between 26.2 and 21.0, and nearer to 21.0, as 100 is nearer to 128 than to 64. To halve the cost, you need about three doublings, because $0.8^3 = 0.51$.
:::

::: figure fig:tar-learning-curve {fig=t4-01-learning-curve width=1 interactive=learn-by-doubling}
A learning curve on two kinds of paper: with equal steps, and with equal factors. On the right it is a straight line. In the moving figure you set the learning ratio and the number of units.
:::

On paper with equal factors the curve of @fig:tar-learning-curve is a straight line. This makes it easy to test: plot the logarithms and hold a ruler to them (@sec:fit-mean-point).

A case of our time is the battery with lithium. In 1991 a battery for one kilowatt hour cost about 9200 dollars, in the money of today. In 2024 it was 78 [@ritchie2026battery]. Up to the end of 2023 the total made grew by a factor of 27 million, which is 24.7 doublings. So each doubling left the part $(78/9210)^{1/24.7} = 0.82$ of the cost.

::: figure fig:tar-check-second-plant {fig=t4-01-check-second-plant width=1}
For question 3 of @chk:what-a-patent-buys. A firm X has made 1000 units, and a firm Y begins now. Both learn with the same ratio.
:::

Do you see why a small lead can become a large one? The one who has made more is cheaper, sells more, and so learns faster. The new one pays for his first units while the old one sells his thousandth. This, and not only the patents, is why it was so hard to catch up with the German dye works. The war of 1914 broke this circle by force, because the blue and the other colours no longer came (@sec:dye-war).

::: check chk:what-a-patent-buys
1. What does the public get from a patent, and when does it get it?
2. The learning ratio of a product is 0.9. What part of the cost is left after three doublings?
3. In @fig:tar-check-second-plant the ratio is 0.8 for both. What does the first unit of firm Y cost, compared with unit 1000 of firm X?
4. Two firms double their total number at different speeds. Which quantity belongs on the axis to the right, the years or the total number made?
:::
