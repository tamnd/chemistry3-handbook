---
title: Good for What?
---

## Three people and one bottle {#sec:vad-three-people}

*Is the method of the five groups good?* Nobody can answer this. Something is missing in the question.

Three people stand around the bottle of drink A. An inspector asks: "Is it under 83 mg/L?" This is the limit in the United States [@harcher2025]. The maker of drink B asks: "Does A have 1 mg/L more than my drink?" A third person has a glass of plain lemonade and asks: "Is there any quinine in it at all?"

::: figure fig:vad-good-for-what {fig=a3-13-good-for-what width=0.9}
Two rulers. With the first one you measure a field, and with the second one a hair. Neither of them is the better ruler.
:::

Take the first one. The groups find about 65 mg/L. The limit is 18 mg/L away. One answer of one group scatters by about 3 mg/L. So the distance is almost six times the scatter, and every one of the five groups gives the right answer to the inspector.

Now the second one. A difference of 1 mg/L is much smaller than the scatter. In @lab:glw-five-groups you found that it takes about 40 groups to see it. For this question the same method is useless.

The third person does not need a sure number at all. She needs to know the smallest amount that the method can tell from nothing (@def:det-quantification).

So the same method is good, useless, and good only if one more thing is known. "Good" is a word about a method *and a question*. A1 said it in this way: validation shows that a method is fit for its purpose (@def:qua-method-validation). In a laboratory the purpose must become a list of numbers. Otherwise there is nothing to test.

## From a question to a number {#sec:vad-question-to-number}

How good must the inspector's method be? Start at the end, with the decision.

The decision is "under or over". It is safe if the result is far from the limit, counted in uncertainties. If the distance is three uncertainties, a wrong decision is rare: chance alone makes it in about one of 740 cases. We take this as our rule for the volume. It is a rule of ours and not a law of nature:

$$ u \le \tfrac13 \times \text{distance from the limit} . $$ {#eq:vad-third}

For the inspector the distance is 18 mg/L, so an uncertainty of 6 mg/L is enough. The groups have about 3. For a drink with 80 mg/L the distance is 3 mg/L, and now the uncertainty must be 1 mg/L. *The same question can need a better method for another bottle.*

::: figure fig:vad-demands {fig=a3-13-question-to-demand width=1}
Three questions about quinine and the numbers that they ask for. The demands are ours, made with the rule of a third.
:::

For the maker of B the distance is the difference that he wants to see. A difference of 1 mg/L needs an uncertainty *of the difference* of about 0.3 mg/L. No limit of detection helps him, and no bias hurts him, as long as it is the same for both bottles.

For the glass of lemonade the demand is a limit of detection. And somebody must show that the thing that glows is quinine. Otherwise "yes" may mean another substance that glows as well.

Look at @fig:vad-demands. Each question asks for other tests. That is why a list of demands comes before the first test. If you test first, you will find that the method can do what it can do, and you will call this enough.

## The words on the list {#sec:vad-words}

Most lists of demands use the same eight words. You know seven of them from A1, F3 and this volume.

::: remark rem:vad-words (Words of a list of demands)
| Word | The question behind it | Where |
| --- | --- | --- |
| selectivity | Does only my substance give the signal? | @sec:qua-six-tests |
| linear range | From where to where does the line hold? | @sec:qua-range |
| limit of detection | What is the smallest amount that I can see? | @sec:det-low-enough |
| trueness | Is the mean right? | @def:tru-trueness |
| recovery | Does a known addition come back? | @sec:tru-known-addition |
| repeatability | How far do my own repeats scatter? | @def:tru-conditions |
| reproducibility | How far do different laboratories scatter? | @def:man-reproducibility |
| robustness | Which small changes does the method survive? | @def:vad-robustness |
:::

One word more needs care: *accuracy*. Some use it for trueness, others for trueness and scatter together. In this volume we say which of the two we mean.

The rules for medicines have such a list [@fdaq2r22024], and so has a guide by European chemists for all laboratories [@eurachem2014]. They tell you which tests to think of. They do not tell you how good your number must be, because they do not know your question.

A useful demand has three parts: a number, a sample and a condition. "The recovery is good" is no demand. "A known addition of 20 mg/L to a real drink comes back between 95 and 105 percent, on three different days" is one. You could fail it. *A demand that nobody can fail tests nothing.*

::: check chk:vad-demand
Three laboratories have written their demands (@fig:vad-check-demand). One demand is far too strict for its question, one is too weak, and one fits.

1. Which is which?
2. What does it cost to be too strict?
3. Rewrite the weak one, so that it fits.
:::

::: figure fig:vad-check-demand {fig=a3-13-check-demand width=1}
Check question. Three questions, and the demand that somebody wrote for each of them. The numbers are invented.
:::
