---
title: A cloud on paper
---

**Not yet tested by a person.** We worked through the table, but no reader has done this lab for us yet.

## The question {#sec:crv-cloud-on-paper}

The hill of @fig:crv-hill-of-a-drop was drawn by a program. Now you draw it yourself, twice. How much does the hill change when the vapour goes from $x = 2$ to $x = 4$? Write down a guess before you begin: the hill at $x = 2$ is ______ times as high as the hill at $x = 4$.

::: lab lab:crv-cloud-on-paper (A cloud on paper) {kind=activity materials=none}

You need a pencil, a ruler and squared paper. The lab takes about 40 minutes, and nothing in it can hurt you.

The table is for the vapour of @ex:crv-cloud, at 20 °C. The second column is the price of the edge, $4\pi r^2\gamma$, in units of $kT$. The third column is the number $N$ of molecules in the drop.

| $r$, nm | edge, $kT$ | $N$ | $\Delta G$ at $x = 2$ | $\Delta G$ at $x = 4$ |
| -------- | -------- | -------- | -------- | -------- |
| 0.25 | 14.1 | 2.2 | | |
| 0.50 | 56.5 | 17.5 | | |
| 0.75 | 127.0 | 59.0 | | |
| 1.00 | 225.8 | 139.8 | | |
| 1.25 | 352.9 | 273.0 | | |
| 1.50 | 508.1 | 471.7 | | |
| 1.75 | 691.6 | 749.1 | | |
| 2.00 | 903.3 | 1118.1 | | |
| 2.50 | 1411.5 | 2183.8 | | |

1. Each molecule gains $kT\ln x$. So $\Delta G/kT = \text{edge} - N\ln x$, with $\ln2 = 0.693$ and $\ln4 = 1.386$. Fill the two empty columns.
2. Draw both curves on one sheet, from $r = 0$ to 2.5 nm and from −300 to +200 $kT$. Leave out the points that fall off the sheet.
3. Read the top of each curve: its radius and its height.
4. Read the radius at which each curve comes back to zero. Divide it by the radius of the top.
5. Compare your two tops with @eq:crv-critical-radius and @eq:crv-barrier.

:::

## Compare

You should find these values.

| $r$, nm | $x = 2$ | $x = 4$ |
| -------- | -------- | -------- |
| 0.25 | 12.6 | 11.1 |
| 0.50 | 44.3 | 32.2 |
| 0.75 | 86.2 | 45.3 |
| 1.00 | 129 | 32.1 |
| 1.25 | 164 | −25.6 |
| 1.50 | 181 | −146 |
| 1.75 | 172 | −347 |
| 2.00 | 128 | −647 |
| 2.50 | −102 | −1616 |

Table: The sums of the lab, in units of $kT$.

The tops lie at 1.55 nm with $182\,kT$ and at 0.78 nm with $45\,kT$. The hill at $x = 2$ is four times as high, because $\ln4$ is twice $\ln2$ and the height goes with $1/(\ln x)^2$.

And the question of step 4? Both curves come back to zero at 1.5 times the radius of the top. This is so for every $x$. You can show it from @eq:crv-hill: the sum is zero when $4\pi r^2\gamma = \tfrac43\pi r^3\,RT\ln x/V_\mathrm{m}$, and that gives $r = 3\gamma V_\mathrm{m}/(RT\ln x)$, which is $\tfrac32 r^*$.

A last look at your sheet. Between the top and the zero the drop still costs more than nothing, and yet it grows. It has left the worst behind. It does not ask where it came from, only which way is down.
