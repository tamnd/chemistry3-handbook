---
title: Close to nothing
---

You look for iron in tap water with a simple colour test. The sample reads 1.5 mg/L. Pure water, treated in the same way, reads 1.2 mg/L. That is the blank of @sec:tru-blank, and you subtract it: 0.3 mg/L. Each reading has a standard uncertainty of 0.28 mg/L, so the difference has $0.28\,\sqrt{2} = 0.4$ mg/L. (The numbers are invented.) What do you write into the report?

## Less than nothing {#sec:rep-less-than-nothing}

You write 0.3 mg/L with $u = 0.4$ mg/L. It is a result like any other.

It may not feel like one, for the doubt is larger than the value. But read what it says. With two standard uncertainties to each side the range goes from −0.5 to 1.1 mg/L. The water cannot hold less than no iron, so you have learned that there is hardly more than 1.1 mg in a litre. If the question was whether the water has 5 mg/L, it is answered (@fig:rep-close-to-nothing).

::: figure fig:rep-close-to-nothing {fig=f3-07-close-to-nothing width=0.85}
The result 0.3 ± 0.4 mg/L, with the standard uncertainty behind the ±. The wide bar is two of them to each side. Part of it lies where no iron content can be. The bar tells what the test can see, and the test does not know where zero is.
:::

What if the sample had read 1.1 mg/L? Then the difference is −0.1 mg/L. A negative content does not exist, but a negative *result* does. It is the difference of two readings that both scatter. For water that has no iron at all, half of such results have to be negative. For water with a true content of 0.3 mg/L it still happens in 23 of 100 cases. If a laboratory never reports a negative result, somebody there is hiding them.

The handbook on radioactivity that we met in @sec:rep-spare-digits is clear about it. All results, "whether positive, negative, or zero, should be reported as obtained, together with their uncertainties" [@marlap2004, 19.3.8]. It adds a limit. When a result is more than three standard uncertainties below zero, chance is a poor excuse, and one should look for a mistake.

## Three ways to hide it {#sec:rep-three-ways}

People have found several ways around the odd-looking number. Each throws something away, as @fig:rep-three-ways-to-hide-it shows.

*"0 mg/L".* The 0.3 is lost, and so is the 0.4. What is left claims more than anybody knows, since a zero looks like a result without doubt.

*"< 1 mg/L".* Many laboratories have one fixed limit for a method, and here we took 1 mg/L. This is better, because the reader learns how well the test can see. But a reader who adds up the iron of ten samples now has to invent a number. Some take 1, some take 0, and some take the half.

*"Not found".* Now even the limit is gone. The same words fit a test that sees a microgram and one that sees nothing below a gram.

::: figure fig:rep-three-ways-to-hide-it {fig=f3-07-three-ways-to-hide-it width=1}
One result and three ways to write less of it. For each way the picture shows what a reader still knows: the value, the doubt, and how well the test could see.
:::

If a law or a customer asks for "less than", give it, but keep the value and its uncertainty beside it. Laboratories have a fixed procedure for such a limit, the [detection limit]{.idx}. It is a subject for A1, the volume on analytical chemistry.

## The mean of what was hidden {#sec:rep-mean-of-hidden}

One hidden number does little harm. The harm comes when somebody takes the mean of many.

We let a computer measure the same water ten times. Its true content is 0.3 mg/L, and each result has $u = 0.4$ mg/L. @fig:rep-mean-of-hidden-zeros has the ten results. Some of them are negative, as they should be.

::: figure fig:rep-mean-of-hidden-zeros {fig=f3-07-mean-of-hidden-zeros width=1}
Ten simulated results for water with 0.3 mg/L, and three means of them. (a) All ten as they were found. (b) The negative ones are written as zero. (c) The negative ones are left out. The line is the true content. We chose a game that is close to the average of many games.
:::

With all ten the mean is right, within its doubt of $0.4/\sqrt{10} = 0.13$ mg/L. The negative results pull down as much as the high ones push up. When you write zero for them, they pull less. When you leave them out, they do not pull at all. In a long series the three means go to 0.30, 0.35 and 0.46 mg/L, and more readings do not help. What was scatter has become a bias. You made it at the desk, after the last measurement was done.

For pure water it is even stranger. There the honest mean goes to zero. The other two never do, so whoever hides the negative numbers will find iron in any water.

## The sentence that leaves your hands {#sec:rep-sentence}

All parts of this chapter fit into one sentence. For Rayleigh's gas it could be this one:

"The nitrogen from nitric oxide that filled the globe weighed 2.3001 g; the standard uncertainty is 0.0009 g, from the scatter of four fillings."

It has five parts (@fig:rep-sentence): what was measured, the value with its unit, the doubt with its unit, the *kind* of doubt, and where it comes from. The last part says also what is not in it. Somebody who knows about balances will see at once that the weights and the purity of the gas are missing, and can ask.

::: figure fig:rep-sentence {fig=f3-07-sentence width=1}
The five parts of a result in one sentence. The words can change and the order too. If one of the parts is missing, somebody will have to write you a letter.
:::

::: check chk:close-to-nothing
1. A test gives −0.2 mg/L with $u = 0.3$ mg/L. Is something wrong with it? And with −1.2 mg/L and the same $u$?
2. Give the range of two standard uncertainties for −0.2 mg/L. What do you tell a person who asks whether the water has more than 1 mg/L?
3. A report says "lead: not found". Which question do you send back?
4. Four results are 0.5, −0.3, 0.1 and −0.1 mg/L. Compare the mean of all, the mean with zeros for the negative ones, and the mean without them.
:::
