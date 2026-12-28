---
title: From a Sack to a Spoon
---

## The sack is not one thing {#sec:pre-sack}

Open the sack and look. There are whole leaves, broken leaves, pieces of stalk and, far below, brown dust. The sack came on a lorry, and every bump has let the small parts fall through the gaps between the large ones (@sec:qst-divide). Do the parts hold different amounts of caffeine? You do not know. And as long as you do not know, a handful from the top is a guess.

So the sack is made smaller in a way that is fair to all of its parts. @fig:pre-quarter shows the old method, which you met in A1. The heap is pressed flat and cut like a cake. Two opposite quarters go away, and the other two are mixed for the next heap. Each round halves the mass.

::: figure fig:pre-quarter {fig=a3-12-quarter-the-heap width=1}
A heap is divided twice. Large and small grains lie in rings, and each quarter reaches from the middle to the edge. So it gets its share of every ring.
:::

How many rounds does it take from 25 kg to our 500 g? After five rounds 0.78 kg are left, and after six 0.39 kg. So stop after five and take the 500 g from a heap that you have mixed once more. It is an hour of work with a shovel, and in the squares of @fig:pre-errors it is worth more than the new instrument.

## One grain in a hundred {#sec:pre-one-in-hundred}

Now let the mixing be perfect. Is every spoon the same? Take a model that you can count. In a sack of light grains one grain in a hundred is dark, and only the dark ones hold the substance that we want.

::: figure fig:pre-three-spoons {fig=a3-12-three-spoons-three-answers width=1}
Three spoons of 200 grains from one sack that is perfectly mixed. Two dark grains are expected in each of them. The places come from a computer that draws lots. A model.
:::

The three spoons of @fig:pre-three-spoons do not agree, and nobody has made a mistake. It is luck. A1 has the formula for this luck: with $N$ grains and a share $p$ of dark ones the count scatters by $\sqrt{(1 - p)/(Np)}$ (@eq:qst-relative).

::: example ex:pre-grains (A spoon with 1,000 grains)
One grain in a hundred is dark. By how much does a spoon with 1,000 grains scatter, and one with 10,000?

In the first spoon ten dark grains are expected, and
$$ \sqrt{\frac{\qty{0.99}{}}{10}} = \qty{0.31}{} . $$
In the second one a hundred are expected, and $\sqrt{0.99/100} = 0.10$. So the first spoon has an error of 31 percent, and the second one of 10 percent.

*Is it sensible?* Ten times the grains give an error that is $\sqrt{10} = 3.2$ times smaller. Compare this with the drops on two roofs, or with the photons of a weak lamp. Whatever comes in single pieces scatters by the root of its number.
:::

::: figure fig:pre-grains-scatter {fig=a3-12-number-of-grains width=1}
The error of a spoon against the number of its grains, when one grain in a hundred is dark. Both axes go in powers of ten. Computed.
:::

An error of 0.5 percent, as good as the new instrument, would need 4 million grains (@fig:pre-grains-scatter). With grains of rice of 20 mg each, that is a load of 80 kg. Nobody carries that to a balance. But there is another way to get four million grains into a spoon.

## The mill makes the spoon larger {#sec:pre-mill}

Grind the sack. No dark matter comes or goes, but each grain becomes many. If a grain gets half as wide, it is half as high and half as deep, too. So it has an eighth of its mass, and the same spoon holds eight times as many grains.

::: figure fig:pre-sack-and-spoon {fig=a3-12-sack-and-spoon width=1}
The same share of dark matter, coarse on the left and ground on the right. The ring is the same spoon. On the left it catches one dark grain or none. A model with drawn lots.
:::

::: law law:pre-grains (The error of a spoon) {evidence=lab:qst-two-colours lean="none: it follows from the scatter of a count, which A1 derives"}
From a well mixed powder the error of a portion falls as one over the root of the number of grains in it. A grain that is ten times narrower gives a thousand times as many grains. So for the same error a thousandth of the mass is enough.
:::

This is why a mill stands at the beginning of so many methods. It is also why the order counts: grind first, then take the spoon. A spoon that is taken before the mill has made its error already, and the mill only makes the error finer.

What does the mill cost? It gets warm, and what evaporates easily goes away. It opens the inside of each grain to the air. It gives a little of its own steel to the powder. Soft parts become dust, and dust is lost first [@harveyac21prep]. So people grind as fine as the question asks for, and no finer.

## An instrument that is content with little {#sec:pre-small-portion}

New instruments need less and less. This is praised in each brochure, and mostly it is good: less to carry, less to dissolve, less waste. But look at it with the eyes of this section.

::: example ex:pre-smaller-portion (From two grams to five milligrams)
A powder has grains of 0.1 mm, and one in a hundred is dark. A grain weighs about 0.0005 mg. The old method takes 2.0 g, and a new instrument is content with 5 mg. What is the error of each portion?

The old portion has $2000/0.0005 = 4$ million grains, and 40,000 of them are dark. Its error is $\sqrt{0.99/40\,000} = 0.5$ percent. The new portion has $5/0.0005 = 10\,000$ grains, and 100 of them are dark. Its error is 10 percent.

*Is it sensible?* The portion is 400 times smaller, and the error is $\sqrt{400} = 20$ times larger.
:::

The better instrument has made the result twenty times worse! It reads its 5 mg perfectly. But these 5 mg no longer speak for the sack. The way out is not a larger instrument. You take the 2.0 g as before and dissolve all of them. A solution has no grains, and each drop of it is like each other drop. Then the instrument may take its microlitre.

The same trap waits wherever a fine beam looks at a solid. A spot of light or of X-rays that is a tenth of a millimetre wide tells you about this spot. If you want to know about the whole coin, you have to look at many spots, or at a wide one.

::: check chk:pre-which-spoon
@fig:pre-check-spoon shows three sacks with the same share of dark matter, and the same spoon in each.

1. Which spoon may speak for its sack?
2. What would help in sack A, and what would help in sack B?
3. Somebody takes twenty spoons from the same place of sack B and is happy because they agree. What does he know now?
:::

::: figure fig:pre-check-spoon {fig=a3-12-check-which-spoon width=1}
For @chk:pre-which-spoon. A: coarse grains, well mixed. B: fine grains, and the sack has been shaken on a lorry. C: fine grains, well mixed. A model.
:::
