---
title: Four readings that go wrong
---

<!-- chb:allow W002, W003 the words are the title of the study -->
In 2006 Dianne and James Watters published a study with first-year students who learned biochemistry. They wanted to know why pH is so hard for them. One student gave the study its title: "I don't know what the log actually is, I only know where the button is on my calculator." All of the students but one failed in a small calculation with logarithms when they had no calculator [@watters2006].

You have come through a whole chapter without that button. The four boxes below test whether it has left you for good. Answer the question in each box before you read on.

::: misconception mis:lgs-button (A logarithm is a button)
Your calculator is broken. Can you say between which two whole numbers $\log_{10} 5{,}000$ lies?

Ask the question: ten to which power is 5,000? The third power is 1,000, and the fourth is 10,000. So the answer lies between 3 and 4. It is nearer to 4, because 5,000 is one halving below 10,000, and $4 - 0.30 = 3.70$. A machine answers without telling you the question (@fig:lgs-button). If you know the question, you can see that an answer is wrong (@sec:lgs-question).
:::

::: figure fig:lgs-button {fig=f1-02-button width=1}
The same number twice. On the left you know what comes out. On the right you know what it means.
:::

::: misconception mis:lgs-twice (pH 3 is not twice as acid as pH 6)
One solution has pH 6, and another has pH 3. How many times more hydrogen ions are in the second?

A thousand times. Three steps of pH are three factors of ten (@fig:lgs-times-or-plus). The quotient of two pH values, $6/3 = 2$, has no meaning at all. It would change if somebody chose another reference than 1 mol/L. The *difference* of two pH values has a meaning, because a step on a logarithmic scale is a factor. Twice as many ions is a step of 0.30, from pH 6 to 5.70 (@sec:lgs-factor).
:::

::: figure fig:lgs-times-or-plus {fig=f1-02-times-or-plus width=1}
From pH 6 to pH 3. The number on the label goes down by one at each step, and the number of dots grows ten times.
:::

::: misconception mis:lgs-gone-after-two (After two half-lives a quarter is left)
In one half-life, half of the atoms decay. Are all of them gone after two?

A quarter is left. In the second half-life half of what is *still there* decays, and there is less of it. The feeling that all must be gone comes from a straight line. If the first half takes 4 days, a line would need 4 days for the second half. That is a candle, which burns down by the same length in each hour (@fig:lgs-candle-or-atoms). An atom does not know how many others have gone (@sec:lgs-half-life).
:::

::: figure fig:lgs-candle-or-atoms {fig=f1-02-candle-or-atoms width=1}
A candle that needs 4 days for its first half, beside 32 atoms with a half-life of 4 days. After 8 days the candle is gone, and a quarter of the atoms is still there.
:::

::: misconception mis:lgs-mean (The mean of two pH values is not the pH of the mixture)
You made a guess for this one at the start of the chapter. Equal volumes of pH 3 and pH 5 are mixed. Is the pH of the mixture 4?

It is 3.30. The *ions* are shared out over the new volume, so the mean belongs to the concentrations. In @fig:lgs-mean-of-ph the middle of the pH ruler is a different place from the middle of the ions. The middle of the pH ruler has a tenth of the ions of pH 3, and the mixture has half of them. On a ruler of factors the larger number wins (@sec:lgs-factor).
:::

::: figure fig:lgs-mean-of-ph {fig=f1-02-mean-of-ph width=1}
Two middles. Above, on the ruler that counts ions, the mixture stands half way between the two solutions. Below, on the ruler that counts factors, the same mixture stands close to the stronger one.
:::

All four have one root. A logarithm counts factors, and we are used to rulers that count amounts. So before you compare two numbers on a scale, ask what one step of it means. Does a step *add* something, or does it *multiply*?
