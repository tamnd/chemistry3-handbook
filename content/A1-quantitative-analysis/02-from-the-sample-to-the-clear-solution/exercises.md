---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture, or numbers from somebody else. Three stars can take an evening, and each of them has a hint in the solutions. All of them are sums and plans on paper. Nobody has to dissolve anything.

## First steps

::: exercise exr:sep-six-steps {level=1 kind=computation}
A method has six steps, and each lets 97 percent of the analyte pass.

1. Which share arrives?
2. How good must each step be so that 95 percent arrive?
3. You can make one single step perfect. What arrives then?
:::

::: exercise exr:sep-water-out {level=1 kind=computation}
The dry matter of a leaf holds 24 mg of iron in 100 g. The fresh leaf holds 88 percent of water. (Invented numbers.)

1. How much iron is in 100 g of the fresh leaf?
2. Another laboratory reports 2.4 mg in 100 g of the fresh leaves. Its dry matter gave the same 24 mg. How much water did its leaves hold?
3. Did the leaves of the second laboratory have less iron?
:::

::: exercise exr:sep-blank-and-spike {level=1 kind=data}
A page from a laboratory, with invented numbers:

| What went through all steps | Iron found |
| --- | --- |
| an empty vessel | 0.8 µg |
| 0.40 g of a powder | 9.2 µg |
| 0.40 g of the powder, and 10.0 µg of iron | 17.6 µg |

Compute the recovery, the iron in the portion, and the content of the powder in µg/g.
:::

::: exercise exr:sep-how-many-washes {level=1 kind=computation}
A filter with a precipitate keeps 2.5 mL of solution. It is washed with 10 mL of water at a time.

1. Which share stays after one wash?
2. How many washes bring the share below one in a thousand, and how much water is that?
3. How much water would you need to reach the same with a single wash?
:::

## Two ideas at once

::: exercise exr:sep-find-the-lie {level=2 kind=data}
@fig:sep-lie is a page from a notebook. One sentence on it cannot be true.

1. Check the recovery.
2. Which sentence is wrong, and why?
3. Name two things that could really have happened.
:::

::: figure fig:sep-lie {fig=a1-02-problem-lie-two width=1}
For @exr:sep-find-the-lie. A page from a notebook. The numbers are invented.
:::

::: exercise exr:sep-tea-washes {level=2 kind=data}
Somebody makes four cups of tea from the same leaves, one after the other. A laboratory measures how much of the brown colour is in each cup (@fig:sep-tea).

1. Compare each cup with the one before it. Which law do you see?
2. How much colour could the water take from the fresh leaves altogether?
3. How much of it is still in the leaves after the fourth cup?
4. After which cup is less than 1 mg left?
5. The leaves are still brown at the end. Does this break the law?
:::

::: figure fig:sep-tea {fig=a1-02-problem-tea-washes width=1}
For @exr:sep-tea-washes. Four cups from the same leaves, and the colour in each cup. The numbers are invented.
:::

::: exercise exr:sep-three-soils {level=2 kind=context}
Three laboratories got the same soil and the question "How much phosphorus is in it?" They report 0.4, 18 and 620 mg/kg. (Invented numbers.) One shook the soil with water. One used a weak solution that takes what sits loosely on the grains. One melted the soil with a flux.

1. Which number belongs to which way?
2. A farmer wants to know if his plants have enough. A fish farmer below the field fears the next rain. A geologist wants to know from which rock the soil came. Which number does each of them need?
3. For each way, name one thing that can be lost or can come in.
4. Write the question again so that three laboratories would answer it with one number.
:::

::: exercise exr:sep-count-the-grains {level=2 kind=data views=true}
@fig:sep-grains shows twenty units of an analyte in grains, before and after a treatment with acid.

1. Which share of the analyte would run through the filter with the liquid, if none of it stuck in the film?
2. The film between the grains holds some, too. Which share arrives without washing, and which with perfect washing?
3. What could bring the rest into the solution?
4. Say the same story in the three views: what you see on the filter, what the particles do, and what you would write as a sum.
:::

::: figure fig:sep-grains {fig=a1-02-problem-count-the-grains width=1}
For @exr:sep-count-the-grains. Each blue dot is one unit of the analyte.
:::

::: exercise exr:sep-good-for-whom {level=2 kind=context}
A method for a trace in river water has a mean recovery of 80 percent, and it wanders between 60 and 100 percent. A method for a tablet has the same mean, and it is steadier, between 76 and 84 percent.

1. In the river it finds 4.0 µg/L. The limit is 10 µg/L. Between which two values can the truth be? Can you decide?
2. In the tablet it finds 400 mg. The tablet should have between 475 and 525 mg. Between which two values can the truth be? Can you decide?
3. The second method is the better one, and still it is the useless one. Explain this to a friend in two sentences.
:::

::: exercise exr:sep-mask-with-a-leak {level=2 kind=computation}
In a solution the neighbour is three times as much as the analyte, and the method sees both alike. A mask binds 99.5 percent of the neighbour. It also binds 4 percent of the analyte.

1. How large is the error without the mask?
2. How large is it with the mask?
3. The next sample has thirty times as much of the neighbour as of the analyte. How large is the error now?
4. Which of the two weak points of the mask would you improve first? Does the answer hold for both samples?
:::

## An evening each

::: exercise exr:sep-how-to-share-the-water {level=3 kind=derivation}
A dry solid holds a salt and keeps the volume $r$ of water. You have the volume $V$ of water and share it into $n$ equal portions.

1. Show that the share of the salt that stays is
$$ \frac{r}{v} \left( \frac{r}{r+v} \right)^{n-1} \quad\text{with}\quad v = \frac{V}{n} . $$
2. Compute it for $V = 60$ mL, $r = 6$ mL and $n = 1, 2, 3, 4, 5, 6$ and 10.
3. What happens in the first portion when $v$ gets as small as $r$? Why does the formula stop there?
4. One wash costs you five minutes. How many portions would you take? Give a reason with numbers.
:::

::: exercise exr:sep-steady-stream {level=3 kind=derivation}
Now the water does not come in portions. It drips slowly onto the wet solid, and as much runs out below as comes in above. Suppose that the film of volume $r$ is always well mixed.

1. Write down how the amount $m$ of the salt in the film changes when a small volume $\mathrm{d}V$ runs through.
2. Solve the equation.
3. How much water, in units of $r$, brings the share below 1 percent?
4. Four equal washes of a film that is already there reach the same 1 percent. How much water do they need?
5. The stream needs less water. Why do laboratories wash in portions all the same?
:::

::: exercise exr:sep-rinse-a-plate {level=3 kind=estimation}
A plate is 24 cm wide. It comes out of salt water with 10 g of salt in a litre, drips off for a moment, and is rinsed.

1. Estimate how much salt water sits on it. Suppose a film 0.1 mm thick on both sides.
2. How much salt is that?
3. How much is left after one rinse with 100 mL, and after two rinses with 50 mL each?
4. Which of your numbers is the weakest? What happens to the last answer if it is wrong by a factor of two?
:::

::: exercise exr:sep-two-places {level=3 kind=data views=true}
@fig:sep-places shows a grain that got an addition, and the same grain after one hour in a weak acid.

1. Count. What does the method find in the portion without the addition, and in the portion with it?
2. Compute the recovery. What content would the report give, and what is the truth?
3. The laboratory now lets the acid work for 1, 2, 4 and 8 hours and finds 4.0, 6.5, 7.8 and 7.9 units. What does the row tell you, and what not?
4. Name a better witness.
5. Write the story in the three views: what the person at the bench sees, what the particles do, and the sum.
:::

::: figure fig:sep-places {fig=a1-02-problem-two-places width=1}
For @exr:sep-two-places. Full dots: the grain's own analyte. Rings: the added one.
:::

::: exercise exr:sep-plan-a-tablet {level=3 kind=context}
A label says that a multivitamin tablet of 1.50 g holds 14 mg of iron. Plan the analysis on paper, from the box to the clear solution. Do not do it: the plan is the answer.

1. What is the basis of the result?
2. How many tablets, which portion, which door?
3. For each step write what can stay behind and what can come in.
4. Which two witnesses walk along, and how large is the known addition?
5. The blank gives 2 µg. Does it matter here? Would it matter for the iron in a glass of tap water, with 20 µg?
:::
