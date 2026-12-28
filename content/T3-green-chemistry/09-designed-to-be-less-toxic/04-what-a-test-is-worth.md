---
title: What a test is worth
---

At the start of the chapter a test pointed at a molecule and cried "harmful". The test is a fair one: of the harmful molecules it finds 80 in 100, and of the harmless it clears 80 in 100. In the pile it looks at, one molecule in ten is harmful. You were asked what the chance is that this molecule is harmful after all. If your guess was 80 percent, you are in good company, and you are wrong.

## The answer: a yes is worth about 31 percent {#sec:dlt-worth}

The quick way to see it is to stop thinking in shares and count a thousand molecules.

::: figure fig:dlt-thousand-dots {fig=t3-09-thousand-dots width=1}
A thousand molecules. A hundred are harmful, nine hundred are harmless, because harm is one in ten. The test finds 80 of the 100 harmful and so rings them. But it also wrongly rings 180 of the 900 harmless, because a test that clears 80 in 100 rings the other 20 in 100, and 20 in 100 of 900 is 180. In all it rings 260. Only 80 of those 260 were harmful. Invented round numbers.
:::

Of the 1000 molecules, 100 are harmful and 900 are not. The test rings 80 of the 100 harmful ones: those are the true alarms. But a test that clears only 80 of every 100 harmless molecules wrongly rings the other 20 in 100, and 20 in 100 of 900 harmless molecules is 180 false alarms. So the test rings $80 + 180 = 260$ molecules in all, and only 80 of them were truly harmful. The worth of a single "harmful" is

$$ \frac{80}{260} = \qty{0.308}{}, $$

about 31 percent. The molecule the test shouted at is more likely harmless than harmful. The number has a name.

::: definition def:dlt-predictive-value (Predictive value of a yes) {lean="none: a definition, with nothing to prove"}
The **predictive value of a test** for a *yes* is the share of the molecules it calls harmful that truly are harmful. Write $f$ for how often it *finds* harm (the share of harmful molecules it calls harmful), $c$ for how often it *clears* the harmless (the share of harmless it calls harmless), and $s$ for how common harm is (the share of all molecules that are harmful). Then the predictive value of a yes is the count of true alarms over the count of all alarms.
:::

Putting the four counts into symbols gives the rule you will reach for every time.

::: theorem thm:dlt-value-of-a-yes (The value of a yes) {lean="none: the count of true alarms over the count of all alarms"}
For a test that finds a share $f$ of the harmful, clears a share $c$ of the harmless, on a pile in which a share $s$ is harmful,
$$ \text{value of a yes} = \frac{f\,s}{f\,s + (1 - c)(1 - s)}. $$ {#eq:dlt-value-of-a-yes}
:::

*Why.* Out of a whole of 1, a share $s$ is harmful and the test rings $f\,s$ of them: the true alarms. A share $1 - s$ is harmless and the test wrongly rings $(1 - c)(1 - s)$ of them: the false alarms. The worth of a yes is the first over their sum. Put $f = c = 0.8$ and $s = 0.1$ and you get $0.08 / (0.08 + 0.18) = 0.308$, the 31 percent from the thousand.

::: figure fig:dlt-check-four-fields {fig=t3-09-check-four-fields width=1}
The same thousand molecules in the four fields of a yes-or-no test (@fig:det-four-fields). Across, the truth; down, what the test said. The two right cells carry a hook, the two wrong cells a cross. A "harmful" is worth the top-left count over the whole top row: 80 of 260. A "safe" is worth the bottom-right over the whole bottom row: 720 of 740. Invented round numbers.
:::

## Why a rare harm makes a yes weak

The culprit is the $s$ in the formula, and it is worth feeling how it bites. When harm is rare, the harmful molecules the test can truly ring are few, while the harmless molecules it can falsely ring are many. The false alarms drown the true ones, however good the test. Make harm rarer, and a yes of the same test grows weaker.

::: figure fig:dlt-rare-makes-weak {fig=t3-09-rare-makes-weak width=1}
One fixed test, finding 80 and clearing 80 of 100, against how common harm is. When one molecule in ten is harmful, a yes is worth 31 percent. When only one in fifty is harmful, a yes of the same test is worth about 7.5 percent. The rarer the harm, the weaker the yes. Computed from the formula.
:::

This is the trap of the whole chapter. In a large library of new molecules, the ones that truly act are usually a small share, so a yes from a flag or a program is weak almost by nature, no matter how clever the tool looks. That is why @def:dlt-structural-alert called an alert a question: the number behind the question is usually small.

## A no is worth more, but it is no promise

Turn the same thousand the other way. The test calls $720 + 20 = 740$ molecules safe, and 720 of them truly are, because the 20 it missed are swamped by the 720 it rightly cleared. A "safe" is worth $720/740$, about 97 percent. The same rarity that makes a yes weak makes a no strong. But look at what the test added. With no test at all, 90 in 100 were safe. The no lifts this to 97.

::: figure fig:dlt-value-of-a-yes {fig=t3-09-value-of-a-yes width=1 interactive=dlt-value-of-a-yes}
Set how often the test finds harm, how often it clears the harmless, and how rare harm is, and read the two worths. Of every hundred it calls harmful, how many are truly harmful; of every hundred it calls safe, how many are truly safe. The book's setting is finds 80, clears 80, one harmful in ten, where a yes is worth 31 and a no is worth 97.
:::

So a test sorts a pile, and it does not close a case. After a *yes* the chance of harm has gone up from 10 to 31 in 100, and after a *no* it has gone down from 10 to about 3 in 100. The yes says where to look first. The no says where to look later. It does not say "safe", for 20 of the 100 harmful molecules are in that pile.

## You cannot make both finds and clears high with one mark

Could you not just build a test that both finds and clears 99 in 100? Rarely, and never by turning one knob. Most tests have a mark, a line past which they cry "harmful". Slide the mark so the test catches more of the harmful, and it also cries wolf on more of the harmless. Finds goes up and clears goes down together. Where you set the mark is a choice about which mistake you would rather make, not a way to escape both.

::: figure fig:dlt-where-to-set-the-mark {fig=t3-09-where-to-set-the-mark width=1}
One test, one mark. As the mark moves from cautious to eager, finds rises, because an eager test catches more harm, and clears falls, because it also flags more harmless molecules. The two cross. No single mark makes both high. Invented curves of the usual shape.
:::

## Two tests in a row do not add up

A last trap. If one test finds 80 in 100, surely two of them find more? That turns on how you join them, and the cautious-looking join does the opposite. Say you act only on a molecule that *both* tests call harmful, so a lone flag is not enough. Then a harmful molecule is caught only when both tests catch it, and if the two err independently the finds multiply rather than add.

::: figure fig:dlt-two-in-a-row {fig=t3-09-two-in-a-row width=1}
Two tests, each finding 80 in 100, joined so a molecule counts as caught only when both catch it. The first catches 80 of the 100 harmful and lets 20 slip. The second catches 80 percent of those 80, that is 64, and lets 16 more slip. Joined this way the pair catches 64 of 100, fewer than the 80 that either test catches on its own. Computed as 0.80 times 0.80, for tests that err independently.
:::

So $0.80 \times 0.80 = 0.64$: two good tests in a row catch fewer of the harmful than either one on its own, because a molecule slips free the moment *one* test misses it. What you buy is a surer yes. The false alarms fall from 180 to 36, and 64 of 100 alarms are then right. Join them the other way, acting whenever *either* test flags, and you catch more of the harm but nearly double the false alarms. Either way stacking tests is not free, and the arithmetic of a chain is the arithmetic of the three gates from the start of the chapter: an *and* between each pair, and shares that multiply.

::: check chk:dlt-four-fields
1. A test finds 90 in 100 and clears 90 in 100. Harm is one molecule in twenty. Build the thousand, or use @eq:dlt-value-of-a-yes, and find the worth of a yes. Is it above or below a half?
2. For the same test, is a "safe" worth more or less than a "harmful"? Say in one sentence why the two differ so much.
3. A laboratory runs two independent screens and keeps only molecules that pass both. Each clears 70 in 100 of the truly safe molecules. What share of the truly safe molecules survive both screens, and what has the laboratory paid for its caution?
:::
