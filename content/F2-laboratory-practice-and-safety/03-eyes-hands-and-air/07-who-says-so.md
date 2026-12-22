---
title: Who wears what, and who says so
---

**A lab on paper.** You need a computer with a spreadsheet, or a pencil and a pocket calculator. No person has tested this page yet. We computed the numbers under "Compare" with a program.

## The question

In 2012 researchers were asked about safety in their laboratories. Of those who answered from universities, 61 percent said that they wear eye protection. In industry it was 83 percent, and in the laboratories of the state 76. Is industry better than the state, or did seven points fall out of the sky? And would the numbers be the same if everybody had answered?

::: lab lab:eha-who-wears (Who wears what) {kind=data data=lab-habits-2016}

These are the shares that the summary of the article prints [@schroeder2016]. The last line is another habit. It is about a form that the institution gives out, on which one judges the risks *before* an experiment.

| | University | State | Industry |
| --- | --- | --- | --- |
| People who answered, $N$ | 991 | 133 | 120 |
| wear a lab coat, % | 66 | 73 | 87 |
| wear eye protection, % | 61 | 76 | 83 |
| judge the risk on such a form, % | 18 | 51 | 43 |

The folder `data/F2/lab-habits-2016/` of this book has them as a file. The article itself is not free, and we read only its summary. So one thing is our assumption: that all $N$ people answered each question.

**Your work.**

1. **Guess first.** Which of the three groups has the least certain number?
2. **The uncertainty of a share.** Ask $N$ people, and a share $x$ of them says yes. Another $N$ people would give another share. The typical distance is
   $$ u = \sqrt{\frac{x\,(1 - x)}{N}}. $$ {#eq:eha-share}
   Compute it for all nine shares. Take $x$ as 0.61 and not as 61.
3. **Draw.** Make nine points on a scale from 0 to 100 percent, with a bar of the length $u$ to each side.
4. **The gaps.** For each habit compare each two groups. The uncertainty of a gap is $\sqrt{u_1^2 + u_2^2}$. Divide the gap by it. Below 2, call it "may be chance". From 2 to 3, call it "probably not chance". From 3 on, call it "not chance".
5. **Who did not answer?** Write down three reasons why people who answer such a survey may differ from people who throw it away. Say for each whether it makes the 61 percent too high or too low.
6. **How bad can it be?** Suppose that only 30 of 100 people who were asked have answered. We invent this number, because the summary does not give it. Suppose too that of the silent ones only 40 percent wear eye protection. What is the true share then? Compare the error with the $u$ of step 2.

:::

## Compare

Do your own work first. Then compare your drawing with @fig:eha-lab-who-wears.

::: figure fig:eha-lab-who-wears {fig=f2-03-lab-who-wears width=0.9}
The nine shares, each with a bar of one standard uncertainty to both sides. The bars of the 991 are hardly wider than their points. Data: Schröder and others, 2016.
:::

- **The uncertainty.** It is ± 1.5 percent for the coats of the 991, and ± 3.8 and ± 3.1 percent for those of the 133 and the 120. For eye protection it is 1.5, 3.7 and 3.4, and for the forms 1.2, 4.3 and 4.5. The two small groups are the uncertain ones. The university has seven to eight times as many people and less than half the uncertainty, because $N$ stands under a root.
- **The gaps.** Here is each gap in percent, and behind it how many times its uncertainty it is:

| | State and university | Industry and university | Industry and state |
| --- | --- | --- | --- |
| coat | 7, or 1.7 times | 21, or 6.1 times | 14, or 2.8 times |
| eye protection | 15, or 3.7 times | 22, or 5.8 times | 7, or 1.4 times |
| form | 33, or 7.3 times | 25, or 5.3 times | −8, or 1.3 times |

Industry and university differ in all three, and chance does not do that. For the coats of industry and the state the number is 2.8, so that gap is probably not chance. But the seven points between industry and the state for the eyes may be chance. Our sum cannot tell them apart. The summary says that industry was "significantly more" compliant than both. The authors had all the answers and may have used a finer test, so with our sum we say neither yes nor no.

- **Who did not answer.** Three reasons, and you may have found better ones. People who care about safety like to answer questions about it. People who had an accident may stay silent, or may be the first to write. People who know that they break a rule may not want to say so, even without a name. The first and the third make 61 percent too high. For the second one nobody knows the direction.
- **How bad it can be.** The true share would be $0.30 \times 61 + 0.70 \times 40 = 46$ percent, 15 less than in the table. That is about ten times the 1.5 percent of step 2.

**What can you conclude?** The $u$ of step 2 is honest, and it answers a small question: what does chance do when we ask $N$ people? It knows nothing about the silent ones. With ten times as many answers it would be three times smaller, and the 15 percent would still be there. You know this pair from F2, Chapter 4. It is the spread and the lean of the ten pours.

And there is one more step between the paper and the bench. All nine numbers are what people *say*. The same summary reports that at universities people followed the rules more when somebody watched them.

Now look at the last line of the table with the eyes of @sec:eha-five-steps. The goggles are on the lowest step, and the form is the place where somebody thinks about the upper ones. At the universities 61 percent said that they use the helmet, and 18 percent that they look at the shelf on the form of the house. Some of the others may do it without a form. What would you ask them next?

## Change one thing

- How many people would you have to ask to know a share near 61 percent to ± 1 percent? We get about 2400.
- Add up all 1244 people as one group. Which share of them wears eye protection? We get 65 percent. Then take the plain mean of the three shares, which is 73. Which of the two would you print in a newspaper, and which group speaks loudest in it?
- Stand at a bicycle path or a building site for ten minutes and count helmets, from a safe place and without any names. Compute $u$. Then ask yourself who rides at that hour, and who does not.
