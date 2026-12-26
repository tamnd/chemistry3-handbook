---
title: One Page on a Paper
---

You measured the caffeine in a cup of tea with a chromatograph in @lab:clm-caffeine-in-tea, or you computed it from the numbers there. You compared it with the paper on 68 teas. How much weight can this comparison carry? This time you test the paper. It is open, and everybody may read it.

::: lab lab:vad-read-a-paper (What does the paper show, and what does it leave open?) {kind=data data=tea-caffeine}

**Write down a guess first.** How many of the eight tests of @rem:vad-words will you find in the paper?

You need the paper [@ayakdas2025], a pencil and the list in @fig:vad-lab-list. If you cannot open the paper, use the box below. It has the sentences that matter, in our words. The numbers stand in `data/A3/tea-caffeine` and `data/A3/validated-methods`.

1. **Your question first.** Write it down with a number. For example: "Has my green tea more caffeine than the mean of the green teas in the paper, by at least 5 mg in a cup of 200 mL?"
2. **Fill in the list.** Read the part on methods. For each test write the number that the paper gives and the *sample* on which it was found: pure caffeine in water, or tea?
3. **Mark the gaps.** Which tests did nobody do? What do the authors say about it?
4. **Judge.** Look at your question from step 1. Which of the gaps touch it, and which do not?
5. **One page.** Write a report: the question, what was shown, what was left open, what you conclude, and what you would do next. Be fair. The authors cannot answer you while you write.

:::

::: figure fig:vad-lab-list {fig=a3-13-lab-paper-list width=1}
The list for a paper. Copy it, or write in the book if it is yours.
:::

**What the paper says, in short.** The line for caffeine had $R^2 = 0.9995$. The standards were pure caffeine in water. Two infusions of each tea were made, and each was measured twice; their scatter was 12.7 percent. The limit of detection was 0.13 mg/L and the limit of quantification 0.40 mg/L. The peak in the tea came at the time of the standard and had the same shape. Tests with a known addition "could not be performed", because no tea without caffeine and no reference material was at hand. A test of small changes "could not be completed".

## Compare {#sec:vad-paper-compare}

*The list.* Shown on standards: the line, and the two limits that follow from it. Shown on tea: the scatter of two infusions, and that the peak looks right. Not shown: trueness, recovery, what another laboratory finds, and robustness.

*What touches the question?* The limits do not. On the mean a cup of green tea had 11 mg in 200 mL. This is 55 mg/L, more than 100 times the limit of quantification.

*The scatter does, and on both sides.* On your side: one infusion scatters by 12.7 percent, about 2.2 mg in a cup with 17 mg. On the side of the paper: its mean comes from 12 green teas, and they differ. So the mean has an uncertainty of its own, 2.1 mg. Together this is $\sqrt{2.2^2 + 2.1^2} = 3.0$ mg, and a gap of 5 mg is not yet sure. More infusions of your tea make only your side smaller. The 2.1 mg stay, and only more green teas could make them smaller.

The missing recovery touches the question, too. If the method of the paper loses a tenth, its mean is about 1 mg too low, and your tea looks stronger than it is. No repeat will show you that.

*And the peak?* The same time and the same shape are good signs. They are no proof, for a second substance can hide under a peak. A second look at another wavelength, or a mass spectrometer, would tell more.

*One page* may end like this: "The paper shows that the method sees caffeine far below the amounts in tea, that two infusions differ by 13 percent, and that green teas differ among themselves. It does not show that the mean is right. I take the mean for green tea as good to about 25 percent. Before anybody says that my tea is stronger, a laboratory should add a known amount to it."

Is the 25 percent a computed number? No. It is a judgement. The 2.1 mg are 19 percent of 11 mg, and the rest is a little room for the missing recovery. Write such a thing down as what it is.

## Change one thing {#sec:vad-paper-change}

*Turn it around.* Read your own report on the tea, or on the food colour of @lab:grt-own-spectrometer, with the same list. How many of the eight tests did you do? Which test would you do first of those that are missing?

*Another question.* Now an inspector asks if a tea sold as "free of caffeine" has less than 1 mg in a cup. Which lines of the list matter now? The limits do, for 1 mg in 200 mL is 5 mg/L. And so does the question if the small peak is caffeine at all.

Who has done this lab? An AI agent read the paper with this list. No class has done it, and nobody has compared two readers of the same paper. That would be a fine thing to do in a class.
