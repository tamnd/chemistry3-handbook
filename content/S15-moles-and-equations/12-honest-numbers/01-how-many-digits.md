---
title: How many digits may you keep?
---

A calculator does not know what a gram is. It gets two or three numbers, and it fills its display. Whether the numbers came from a careful scale or from a guess, it shows ten digits each time.

So you have to do the last step yourself. You cut the tail.

## Cut the tail {#sec:sig-cut-the-tail}

A display of 5.0 g does not say that the mass is 5 g and nothing more. The scale has steps of 0.1 g. It shows 5.0 for each mass between 4.95 g and 5.05 g. Do the sum with both ends. The smaller mass gives 2.59 g of CO₂, and the larger one gives 2.65 g.

Now go through the ten digits from the right, and ask each one the same question: does the scale know you?

::: figure fig:sig-cut-the-tail {fig=s15-12-cut-the-tail width=1 interactive=cut-the-tail}
The same result with ten digits, with three and with two. The orange bar is what the scale allows, from 2.59 g to 2.65 g. The blue bar is what the written number claims.
:::

Look at the two bars in @fig:sig-cut-the-tail. Who writes 2.62 g claims that the gas is between 2.615 g and 2.625 g. The scale cannot defend that. Who writes 2.6 g claims a mass between 2.55 g and 2.65 g, and this is what the scale knows. Who writes 3 g is right too, but gives away something that was paid for.

So the answer is 2.6 g. It has two digits, as the 5.0 g has.

## Which digits count? {#sec:sig-which-digits-count}

Zeros are the difficult ones. Some zeros were measured. Others only keep the point in its place.

::: informal (In this book we say)
The *significant digits* of a number are the digits that the measurement gives you. Begin to count at the first digit that is not a zero, and go on to the last one that is written. Volume F3 has more about them in Chapter 7.
:::

::: figure fig:sig-which-digits-count {fig=s15-12-which-digits-count width=1}
Four numbers and their digits. The digits that count stand in a box.
:::

The zeros in front of 0.0050 say only how small the number is. Write 5.0 mg in place of 0.0050 g, and they are gone. The zero at the end is a different thing. It says that somebody looked at this place and found a zero there. So 5.00 g is a stronger sentence than 5.0 g.

What about 500 g? You cannot see if the two zeros were measured. A power of ten makes it clear: 5 × 10² g has one digit, and 5.00 × 10² g has three.

## The weakest number decides {#sec:sig-weakest-link}

A chain is as strong as its weakest ring. A sum is like that. In the sum for the cup, two rings are strong. The molar masses have four digits each. The third ring is the 5.0 g with its two digits, and there the chain would break.

::: figure fig:sig-weakest-link {fig=s15-12-weakest-link width=1}
The sum as a chain. The thin ring is the number with the fewest digits.
:::

::: law law:sig-weakest (The weakest number decides) {lean="none: a rule of thumb for writing numbers, with nothing to prove"}
1. *Multiply or divide:* the result gets as many digits as the number with the fewest digits.
2. *Add or subtract:* look at the places, not at the number of digits. The result ends at the last place that all numbers have.
3. Numbers that were counted or fixed do not limit the result.
:::

This is a rule of thumb. It can be off by about one digit's worth, and @sec:how-the-width-travels has a finer way. For the sums of this volume it is good enough.

::: example ex:sig-milestone (The sum of the cup, twice)
**In words.** Divide the grams of soda by its molar mass. One mole of soda gives one mole of CO₂. Multiply by the molar mass of CO₂.

**Before the lab.** The recipe says 5.0 g. Two digits go in.
$$ \frac{\qty{5.0}{g}}{\qty{84.01}{g/mol}} \times \qty{44.01}{g/mol} = \qty{2.6}{g}. $$

**After weighing.** The pocket scale has steps of 0.01 g, and it shows 4.97 g. Three digits go in.
$$ \frac{\qty{4.97}{g}}{\qty{84.01}{g/mol}} \times \qty{44.01}{g/mol} = \qty{2.60}{g}. $$

**Check by estimate.** The gas has 44 of the 84 parts of the soda, a little more than half. Half of 5 g is 2.5 g.
:::

Did you see the zero in 2.60 g? A calculator shows 2.603615046, and many people write 2.6 because "the zero is nothing". Here the zero is the third digit, and you paid for it with a better scale.

::: example ex:sig-density (A pebble of metal)
A piece of metal has the mass 24.0 g. In a measuring cylinder it pushes the water up by 8.9 mL. What is its density?

**In words.** Divide the mass by the volume.
$$ \frac{\qty{24.0}{g}}{\qty{8.9}{mL}} = \qty{2.7}{g/mL}. $$

**Digits.** The calculator shows 2.696629213. The mass has three digits and the volume has two, so the result has two.

**Check by estimate.** 27 divided by 9 is 3. So the answer is a little less than 3.

Aluminium has 2.70 g for each cm³, so the metal can be aluminium. Iron with 7.87 is struck out.
:::

## Numbers without a doubt {#sec:sig-counted}

Lay 20 coins on the table and count them. The number is not 20.0 and not "about 20". It is 20, with as many zeros behind the point as you like. The same holds for the small 2 in H₂O and for the large 2 in 2 H₂. Nobody measured them.

::: figure fig:sig-counted-not-measured {fig=s15-12-counted-not-measured width=1}
Counted on the left, measured on the right. A counted number does not take part in the search for the weakest ring.
:::

There is one more kind. The number in a mole, 6.02214076 × 10²³, was fixed by people, as @sec:how-the-number-was-fixed tells. It has no doubt either. But when you write 6.02 × 10²³, you have cut it yourself to three digits.

A small thing follows from this. Some lists give 28.01 g/mol for N₂, and the table of this volume leads to 28.02. The lists add longer masses and round once at the end. We round each atom first. Neither is a mistake, and with three digits both are 28.0.

## Round at the end {#sec:sig-round-at-the-end}

When do you cut? Once, in the last line.

::: figure fig:sig-round-at-the-end {fig=s15-12-round-at-the-end width=1}
The same sum on two sheets of paper. On the left all digits stay in the calculator until the last line. On the right each line is cut to one digit too early.
:::

Each cut moves the number a little. On the right side of @fig:sig-round-at-the-end the moles go from 0.05916 to 0.06, and this small step comes out as 0.04 g of gas. So leave the digits in the calculator. When you write a line in between on paper, write one or two digits more than you need.

::: misconception mis:sig-more-digits (More digits are more exact)
*"2.619331032 g is better than 2.6 g, because it is more exact."* The digits after the 2.6 come from the calculator, and it knows nothing about your cup: @sec:sig-weakest-link tells where your digits end. @fig:sig-misconception-more-digits shows the same trap with two rulers. In a study 153 pupils of a school in Germany compared the falling times of two balls [@kok2019]. All saw equally many readings, with two, three or four digits after the point. Nobody with two digits gave up a right answer after seeing the readings. In the two other groups about one in ten did. In a later study with students at a college in the United States the number of digits seemed to make no difference [@wan2021]. In neither of the two did more digits help.
:::

::: figure fig:sig-misconception-more-digits {fig=s15-12-misconception-more-digits width=1}
Two rulers on one pencil. The upper one is cheap and right. The lower one was printed too short, and it has finer marks.
:::

::: check chk:how-many-digits
1. @fig:sig-check-digits has four sums with the display of a calculator. Write each result with its honest digits.
2. How many digits has 0.0600 mol? Say which zeros count.
3. A friend counts 24 eggs with a mass of 1.44 kg. He says: "24 has two digits, so one egg has 60 g, and I may not say more." What does he overlook?
:::

::: figure fig:sig-check-digits {fig=s15-12-check-digits width=0.95}
Four sums for the first question.
:::
