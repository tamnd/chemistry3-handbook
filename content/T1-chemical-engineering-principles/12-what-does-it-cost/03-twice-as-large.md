---
title: Twice as large
---

At the market you find two jars of honey. The small one has 250 g and costs 4 euros. The large one has 500 g and costs 6.50. Nobody is surprised. But *why* is it so? Is the honey in the large jar worse?

It is the same honey. But the large jar needs only one lid, one label and one place in the truck. And it needs less glass for each gram. The last reason is the interesting one, because it is geometry, and it holds for a jar as for a tank as high as a house.

## A wall and what it holds {#sec:cos-wall-and-volume}

A tank costs what its wall costs: steel, welding, paint. It holds what its volume holds. Make each length twice as large. The volume grows by $2^3 = 8$, and the wall by $2^2 = 4$ (@fig:cos-wall-and-volume). Eight times as much fits in, and the wall costs four times as much. Each litre has now half the wall.

::: figure fig:cos-wall-and-volume {fig=t1-12-wall-and-volume width=1 interactive=cos-wall}
Two tanks of the same shape. The large one is twice as wide and twice as high. Eight small ones would fill it, and their walls together are twice as much sheet as its own. Turn the picture and count.
:::

Now you want only *twice* the volume. Each length grows by the cube root of 2, which is 1.26, and the wall by $1.26^2 = 1.59$:
$$ \frac{\text{wall}_2}{\text{wall}_1} = \left(\frac{\text{volume}_2}{\text{volume}_1}\right)^{2/3} . $$

If a plant were made of thin tanks only, a double plant would cost 1.59 times as much. A real plant has pumps, pipes, instruments and a control room, too. A control room for a double plant is no larger. A pressure vessel needs a thicker wall when it is wider, and there the saving is gone. All this together gives a rule that people have used for a long time.

::: remark rem:cos-size (The rule of 0.6)
When two plants or two machines of the same kind differ in size only, their capital costs behave about as
$$ \frac{C_2}{C_1} = \left(\frac{\text{size}_2}{\text{size}_1}\right)^{\alpha}, \qquad \alpha \approx \qty{0.6}{} . $$ {#eq:cos-size}
This is a rule of thumb and no law. It comes from comparing bills and not from a balance.
:::

::: example ex:cos-double-size (Twice, and ten times)
*The question.* A plant for 1000 t in a day costs 500 million dollars. What does one for 2000 t cost, by the rule? What does one for 10 times the size cost, and what does it cost for each tonne of a day?

*Twice:* $2^{0.6} = 1.52$. So it is 760 million, and not 1000.

*Ten times:* $10^{0.6} = 3.98$. For each tonne of a day it is $3.98/10 = 0.40$, so 40 percent.

*Look back.* Here is the answer to the question of the chapter's first page: less than twice. The words "by the rule" belong to the answer. With $\alpha = 0.8$ the double plant costs 870 million, and with 0.4 it costs 660.
:::

## How good is the rule? {#sec:cos-how-good}

::: figure fig:cos-cost-against-size {fig=t1-12-cost-against-size width=1}
The rule on two kinds of paper. On the left with equal steps it is a curve that gets flatter. On the right with powers of ten it is a straight line, and its slope is the exponent. The band goes from 0.4 to 0.8.
:::

How far off can one be? An American laboratory keeps a list of exponents for the parts of power plants, with fans, pumps, pipes, ash silos and roads. We counted 159 numbers in its tables [@netlscaling2025]. They go from 0.00 to 0.90. Between 0.6 and 0.8 lie 99 of them. Twelve lie below 0.1: things that a larger plant does not need in a larger size.

So 0.6 is a good first guess for a whole plant and a poor one for a single part. And the laboratory gives each exponent a range of sizes. Outside the range it does not hold. Remember this from Volume F2: when something gets larger, not everything grows in the same way. Say "scale-up", and an engineer hears "careful".

::: figure fig:cos-one-large-or-ten-small {fig=t1-12-one-large-or-ten-small width=1}
One plant for 1000 t in a day, or ten plants for 100 t. By the rule the ten cost 2.5 times as much. What the rule does not see stands on both sides.
:::

One large plant or ten small ones? By the rule one small plant costs $500 \times 0.1^{0.6} = 126$ million dollars, and ten of them 1256 million. That speaks for the large one. But when it stops, everything stops. Its ammonia has to travel a long way to the fields. Ten small plants can stand where the fields are, one after another can be built, and one can be repaired while nine run. The rule tells you what the plant costs. It does not tell you what you need.

## Where the rule ends {#sec:cos-rule-ends}

A tower comes to its place on a truck, under bridges and round corners. One day it is too wide for the road. Then the firm must build two smaller ones, or a second row of everything, a second *train*. At this size the cost jumps (@fig:cos-where-the-rule-ends).

::: figure fig:cos-where-the-rule-ends {fig=t1-12-where-the-rule-ends width=1}
The cost of a plant for each tonne of a day. We let the largest single train end at 3000 t in a day, our round number. Behind it two trains of half the size are needed, and the saving begins anew.
:::

In our picture a plant for 3000 t costs 967 million as one train. As two trains of 1500 t it costs 1275 million.

The limit is not fixed for ever. It moves when somebody builds a better crane, a better compressor or a better wall. In September 1913 the first ammonia plant of the world, in Oppau on the Rhine, made 30 t in a day. In 1991 one plant of the same firm made 1800 t [@appl1997]. A report of 2016 speaks of 3300 t in a single train [@pattabathula2016].

::: figure fig:cos-history-first-large-plants {fig=t1-12-history-first-large-plants width=1}
Ammonia in a day, drawn as squares with the right areas. Below them are two plants that one author has put side by side: 1940 with coke, and 1991 with natural gas [@appl1997].
:::

Look at the last two rows of @fig:cos-history-first-large-plants. The plant of 1940 needed 1800 people and 88 GJ for each tonne. The plant of 1991 made more than twice as much with 100 people and 28 GJ, and it cost less than a third, in the money of the same year. Size is a part of this, and better chemistry is another. And 1700 workplaces were gone. Whether that is a cost, and whose, is a question for @sec:cos-line-of-the-firm.

::: figure fig:cos-check-size {fig=t1-12-check-size width=1}
For question 1 below. The costs of three kinds of equipment, on paper with powers of ten.
:::

::: check chk:cos-size
1. Read the exponents of the lines A, B and C in @fig:cos-check-size. Which could be a tank, which a row of equal small filters, and which a control room?
2. A small dairy buys a tank with three times the volume of the old one. By the wall it should cost how many times as much?
3. Somebody estimates a plant of 5 t in a day from one of 5000 t with the rule. What do you say?
4. Why does a row of ten equal machines have the exponent 1?
:::
