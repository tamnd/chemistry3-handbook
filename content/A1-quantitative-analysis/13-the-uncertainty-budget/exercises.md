---
title: Problems
---

One star is a first step, and two stars need two ideas. Three stars can take an evening, and each of these problems has a hint in the solutions. A calculator is enough. The numbers are invented, if nothing else is said, and $k$ is 2.

## First steps

::: exercise exr:ubg-three-sources {level=1 kind=computation}
A titration has three sources: the standard with 0.5 percent, the end point with 1.2 percent and the glass with 0.3 percent.

(a) How large is the total?

(b) The result is 250 mg. How large is its standard uncertainty in milligrams, and how do you write it with $U$?

(c) Compute the three shares. Which step do you look at first?
:::

::: exercise exr:ubg-from-big-u {level=1 kind=computation}
Turn each printed line into a standard uncertainty, with its unit. For the first two, give it in percent as well.

(a) A flask: "100 mL ± 0.08 mL".

(b) A test report: "25.0 ± 0.6 mg/L, coverage factor 2, about 95 percent".

(c) A certificate of sodium chloride: "99.835 % ± 0.020 %, $k = 2$" [@srm919b].

(d) A notebook: "14.21, 14.29 and 14.25 mL, mean 14.25 mL".
:::

::: exercise exr:ubg-which-rules {level=1 kind=data}
@fig:ubg-problem-rules has the sources of three methods as squares, in percent.

(a) Estimate the total of each from the picture, and then compute it.

(b) In which method does it help most to halve one source? By how much does the total fall there?

(c) In which method would you tell the head of the laboratory "one new thing will not do it"?
:::

::: figure fig:ubg-problem-rules {fig=a1-13-problem-which-rules width=1}
For @exr:ubg-which-rules. Three methods, each with its sources as squares. The number in a square is the length of its side in percent.
:::

## Two ideas at once

::: exercise exr:ubg-two-laboratories {level=2 kind=data}
Three laboratories got tablets of one box (@fig:ubg-problem-two). Laboratory A finds 496 ± 8 mg, B 487 ± 6 mg and C 484 ± 4 mg.

(a) Do A and B agree? Compute the difference and its $U$.

(b) Do A and C agree? Their bars touch at 488 mg. Is touching enough?

(c) All three bought their iodine from the same shop, and it came from one bottle. Which of the numbers would you change, and in which direction?
:::

::: figure fig:ubg-problem-two {fig=a1-13-problem-two-laboratories width=1}
For @exr:ubg-two-laboratories. Three results for one box of tablets, with bars for $k = 2$.
:::

::: exercise exr:ubg-find-the-lie {level=2 kind=data}
@fig:ubg-problem-lie shows the last page of a report on the hardness of a water. One line of it cannot be true, whatever the laboratory did.

(a) Which line is it? You need no calculator to see it.

(b) What did the writer compute in place of the right number?

(c) Compute the line again, and then the result with $U$.
:::

::: figure fig:ubg-problem-lie {fig=a1-13-problem-lie-thirteen width=1}
For @exr:ubg-find-the-lie. The budget of a hardness of water. One number is a lie.
:::

::: exercise exr:ubg-juice-from-a-line {level=2 kind=data}
The vitamin C in a juice is measured with a calibration line. The slope is $B = 0.0400$ L/mg, and the points scatter by $s = 0.0015$. There are $N = 6$ standards with the mean 5 mg/L, and $S_{cc} = 70$ mg²/L². The juice was thinned 100 times and read once. It lies at 4.25 mg/L.

(a) Use @eq:cal-read-back to find the standard uncertainty of the 4.25 mg/L, and turn it into percent.

(b) The thinning has 0.5 percent. The boxes of this juice differ by 1.5 percent, as somebody has found with another and better method. Combine the three for "the vitamin in a box of this juice", and give the result with $U$.

(c) Which share has the calibration line? Is it worth reading each glass four times?

(d) A friend measures ten boxes with *your* line and finds that they scatter by 1.8 percent. He takes this 1.8 and adds the line of (a) once more. What is wrong?
:::

::: exercise exr:ubg-story-to-bones {level=2 kind=context views=true}
Here is a story. "On a Sunday in July I took one bottle of water from the well of my aunt. It stood in the car until Tuesday. Then I took 10 mL of it with a pipette and added the powder from the packet. The liquid got pink, and the instrument compared the pink with four glasses that I had made from a tablet with nitrate. I read it twice: 41 and 43 mg/L. So the well has 42 ± 1 mg/L."

(a) *Draw* the strip of seven verbs, and hang each thing of the story under its verb.

(b) *Draw* the bones, with at least five large ones.

(c) *Write numbers.* Which bone does the "± 1" come from? Give two bones a number that you can defend, and write a question mark at the others.

(d) Which of the bones could not be found even with a hundred readings of this bottle?
:::

::: exercise exr:ubg-ratio-of-two {level=2 kind=computation}
One laboratory measures two brands on one day with one bottle of iodine. Brand 1 has 496.0 mg and brand 2 has 478.1 mg. The sources are the iodine with 0.30, the end point with 0.60, and the glass with 0.10 percent for both. The repeats have 0.40 percent for brand 1 and 0.60 for brand 2.

(a) What is the ratio of brand 2 to brand 1?

(b) Which source goes out for sure? Compute the uncertainty of the ratio.

(c) Does brand 2 truly have less?

(d) The same person did all end points on one afternoon. How large is the uncertainty if the end point goes out as well? How could the laboratory test if it does?
:::

::: exercise exr:ubg-good-enough-for-whom {level=2 kind=context}
The result is 496 ± 8 mg. Three people ask for it.

- A buyer wants to know if the box has about what the label says.
- An inspector has a rule: the mean of a box must have at least 97.5 percent of the label of 500 mg.
- The factory wants to see at once when the filling machine drifts by 1 percent.

(a) For whom is the result good enough? Answer for each, with a number.

(b) For one of them the *absolute* value is not needed. Which bones go out of his question?

(c) The inspector finds a box with 489 ± 8 mg. What may he say, and what not?
:::

## An evening each

::: exercise exr:ubg-a-third {level=3 kind=derivation}
The law of this chapter says: a source below a third of the largest one adds less than 6 percent to the total.

(a) Show it. Begin with two sources, $u_1$ and $u_2 = x u_1$, and find the total as a multiple of $u_1$.

(b) There are other sources, too, with the sum of squares $R$. Show that the small one then adds even less.

(c) How many sources, each a third of the largest one, make the total one and a half times as large as the largest?

(d) From which $x$ on does the small source add less than 1 percent?
:::

::: exercise exr:ubg-when-to-stop {level=3 kind=derivation}
A method has the scatter $s$ for a single run, and all other sources together have $u_0$. You do $n$ runs and take the mean.

(a) Write the total as a function of $n$. At which $n$ do the repeats weigh as much as all the rest?

(b) For the tablets $s = 0.90$ percent. Find this $n$ when you compare the repeats with the iodine only, and when you compare them with all three other sources.

(c) Find the first $n$ from which on one more tablet makes the total smaller by less than 1 percent of itself.

(d) Each tablet costs 10 dollars, and halving the end point costs 500 dollars once. The laboratory wants a total of 0.70 percent for each analysis. After how many analyses has the end point paid for itself? Take the numbers of the tablets.
:::

::: exercise exr:ubg-salt-in-the-soup {level=3 kind=estimation}
Somebody cooks 2 litres of soup with one flat teaspoon of salt and one stock cube, and you eat a plate of it. How many grams of salt did you eat, and how sure is that number?

(a) Draw the bones. Think of the spoon, the cube, the pot and the plate.

(b) Estimate each input and its uncertainty. A teaspoon of salt is about 6 g, and a cube has about 4 g.

(c) The spoon and the cube are *added*, and the rest is multiplied. How do you combine them?

(d) Which tool of the kitchen would you use to make the answer better?
:::

::: exercise exr:ubg-blood-test {level=3 kind=data}
A substance in the blood of a healthy person goes up and down by 5 percent from day to day. The method of the laboratory has 3 percent (@fig:ubg-problem-blood). In spring a person has 100 units and in autumn 109. These numbers are invented, and this is a problem about bars. Whoever has a real result talks with a doctor about it.

(a) How large is the standard uncertainty of the difference, in percent? Take all four sources.

(b) Is the 109 a sign that something has changed?

(c) The laboratory buys an instrument with 1 percent in place of 3. How much does it help this person?

(d) How large must the change be before two single tests can show it with $k = 2$? What could the person and the doctor do to see smaller changes, without any new instrument?
:::

::: figure fig:ubg-problem-blood {fig=a1-13-problem-blood-test width=1}
For @exr:ubg-blood-test. How much a person changes from day to day, and how much the method scatters, as bars of one standard uncertainty.
:::

::: exercise exr:ubg-squared {level=3 kind=derivation views=true}
A salt falls apart into two ions of equal amount. In its saturated solution each ion has the concentration $c$, and the constant of the salt is $K_\mathrm{sp} = c^2$. The concentration is known to 2 percent.

(a) *Draw* a square with the side $c$, and beside it one with the side $c(1 + \delta)$. Which parts are new? How large are they for $\delta = 0.02$?

(b) *Derive* the relative uncertainty of $K_\mathrm{sp}$. A friend says: "Two factors with 2 percent each, so $\sqrt{2^2 + 2^2} = 2.8$ percent." Where is the fault?

(c) *Turn it round.* A table has $K_\mathrm{sp}$ with 10 percent. How well do you know $c$?

(d) *Say it in words*, without a formula: when do two factors add their errors straight?
:::

::: exercise exr:ubg-promise {level=3 kind=context}
A shop wants to print a promise on its box and asks the laboratory for a sentence. The laboratory has its result, 496 ± 8 mg for the mean, and the five tablets, which scatter by 4.5 mg.

(a) "Each tablet has at least 490 mg." Take the numbers as they are and a bell for the tablets. About how many tablets in a hundred would break this promise, if the true mean is 496 mg?

(b) Give the $U$ for a *single* tablet of this box, taken by chance. Which two uncertainties do you combine?

(c) Write a promise that the laboratory can sign, for the mean, and one for a single tablet.

(d) The shop asks: "Can we use the sentence for the box of next month?" Which verb of the strip answers this?
:::
