---
title: What the test does not say
---

The curve has crossed the line. What do you know now? Exactly one sentence: *in this glass there was at least one piece of DNA on which both primers could sit, facing each other, not too far apart.* It is a strong sentence, and it is short. People like to make it longer.

## Four sentences that are not in it {#sec:pcr-four-sentences}

::: figure fig:pcr-four-things {fig=b3-12-four-things-not-said width=1}
What a crossing point says, and four things that it does not say.
:::

*Living or dead.* DNA is a sturdy molecule (@sec:dna-rna-breaks). It stays when the cell that made it is long gone. The primers sit down on it just the same. The test finds a text and not a life.

*Much or little.* "Yes" is a word without a size. The crossing point says a little more, but only beside a ladder or a second glass with the same mixture (@sec:pcr-crossing-point).

*Here or elsewhere.* The test finds what is in the glass. How it came there is another question. One drop of an old, finished glass holds millions of copies with the right ends. If a trace of it comes to the next sample, it is copied as well as the real thing. So laboratories keep the work before the cycles and the work after them in separate rooms [@wikipediapcr2026].

*The whole or a piece.* Our two primers say something on 1024 letters of a gene with 1431. What stands to the left and to the right of them could be missing, and the curve would be the same.

What such a result means for a person is not in this book. It needs to be known where the sample came from, when it was taken and what else was seen. People are trained for this, and a curve is only one of the things that they look at.

## And what does a "no" say? {#sec:pcr-what-a-no-says}

A curve that stays flat has more than one reason. The text was not there. Or a part was forgotten, or something in the sample held the enzyme up. So a laboratory adds a control: a glass where the text is known to be, which must say "yes", and one with water in place of the sample, which must say "no". When a control fails, all other glasses say nothing.

There is one more reason, and no control finds it. It is chance.

::: example ex:pcr-three-in-four (Three molecules, four glasses)
A sample has three molecules of the text. You stir well and pour it into four equal glasses. How often does one certain glass get none?

Each molecule goes to another glass with the chance 3/4. All three do so with the chance
$$ \left(\frac{3}{4}\right)^3 = \qty{0.42}{} . $$
So in two of five cases your glass says "no", and it is right: it has nothing in it. The sample had something.
:::

::: figure fig:pcr-one-in-two {fig=b3-12-one-in-two-glasses width=1}
Three molecules are dealt out to four glasses, six times. Simulated with a fixed seed. An empty glass stays empty, however many cycles it runs.
:::

Would more cycles help? No. *Zero times a thousand million is zero.* What helps is more glasses or more of the sample. Of the 64 ways to deal three molecules to four glasses, 24 give three glasses with a "yes", 36 give two, and 4 give one. None gives zero, as long as you run all four.

This chance has a good side too. Deal a sample out to thousands of small drops, let each of them say yes or no, and count. From the share of the empty ones you can compute how many molecules there were, *without a ladder and without a yield.* The method is called digital PCR, and problem @exr:pcr-mean-of-one has its formula.

## Tell it to a friend {#sec:pcr-tell-a-friend}

A friend says: "They did a PCR with 40 cycles, so they find everything." You can now sort this out. A piece of text that is there will most likely be found, even if it is one molecule. A piece that was not in the drop will not be found with four hundred cycles. And many cycles have a price: whatever else can double, a trace from the next room or two primers that met, has time to do so.

Then say what the glass can say. "There was a text between these two arrows in this drop." All the rest is the work of people who ask more than one question.
