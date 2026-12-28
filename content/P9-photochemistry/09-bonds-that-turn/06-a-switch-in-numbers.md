---
title: A Switch in Numbers
---

**All numbers of this lab are invented. No real substance has them.** We chose them so that the sums are short and the answers differ. Measured numbers for azobenzene in methanol exist [@ladanyi2017], but the paper is not open, and we have read its summary only.

**Not yet tested by a person.** A program has done the sums. No class has.

::: lab lab:ret-a-switch-in-numbers (Which colour turns a switch on, and which turns it off?) {kind=data data=P9/switch-model materials=none}

*The question.* A switch has two forms, and three colours are on the table. Which colour gives the most of the bent form? Which gives the least? And which one gets there first?

| Colour | $\varepsilon_t$, straight | $\varepsilon_c$, bent | $\Phi_{t\to c}$ | $\Phi_{c\to t}$ |
| :--- | ---: | ---: | ---: | ---: |
| 340 nm | 20,000 | 1500 | 0.15 | 0.35 |
| 390 nm | 1000 | 1000 | 0.20 | 0.40 |
| 440 nm | 400 | 1500 | 0.25 | 0.50 |

: The invented switch. $\varepsilon$ in L/(mol cm). The same numbers are in the file `switch.csv` of the data folder.

*Before you start.* At 390 nm both forms take the same share of the light. Write down what mixture you expect there.

*What you do.*

1. Compute for each colour the two products $\varepsilon_t\Phi_{t\to c}$ and $\varepsilon_c\Phi_{c\to t}$.
2. Compute $x_\mathrm{pss}$ from @eq:ret-mixture.
3. Add the two products of each colour. This sum is the rate of the approach, for lamps that give equally many photons.
4. Draw one bar for each colour, 10 cm long, and colour the part that is bent.
5. Choose a colour for "on" and one for "off".

*Questions.*

- *(a)* Was your guess for 390 nm right? What decides there?
- *(b)* You begin with straight molecules, shine with 340 nm to the end, then with 440 nm to the end. How large is the change of the share?
- *(c)* A maker says: "Our switch goes from 0 to 100 percent." With which two of the twelve numbers would that be possible, and what would they have to be?
- *(d)* With 340 nm the switch comes to rest in ten seconds. How long does the same way back take with 440 nm, for a lamp with equally many photons?

*What we found with a program.* The mixtures are 85.1, 33.3 and 11.8 percent of the bent form. The sums are 3525, 600 and 850. *(a)* At 390 nm the light is shared equally, and so only the yields decide: $0.20/(0.20 + 0.40)$ is one third and not one half. *(b)* From 85.1 to 11.8, so 73 parts in a hundred. *(c)* The plain way is $\varepsilon_c = 0$ at the first colour and $\varepsilon_t = 0$ at the last one: each form must be blind for the light that made it. A yield of zero in the same product would do it too. *(d)* The sum is $3525/850 = 4.1$ times smaller, so about 41 s.

*What it does not show.* The table acts as if the solution were so thin that no molecule stands in the shade of another. And it has no way back in the dark. @exr:ret-lamp-strength has one.
:::
