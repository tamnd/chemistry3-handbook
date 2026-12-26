---
title: Atoms or reactions?
---

You have two ways to balance a box now. One uses the extents, the other one the atoms. Which of them needs less work? And can they disagree?

## One box, two ways {#sec:rxb-two-ways}

::: example ex:rxb-two-reactions (Two reactions, solved twice)
*The question.* 100 mol of methane and 300 mol of steam go into a box. Two reactions run:
$$ \begin{aligned} &\ce{CH4 + H2O -> CO + 3H2} \\ &\ce{CO + H2O -> CO2 + H2} . \end{aligned} $$
What comes out (@fig:rxb-reformer-sheet) has 22 mol of methane and 30 mol of carbon dioxide. Find the steam, the carbon monoxide and the hydrogen. The numbers are ours, and the box is a model.

*First way, with the extents.* Call them $\xi_1$ and $\xi_2$, in moles for this basis.
$$ \begin{aligned} \text{methane:} \quad & 22 = 100 - \xi_1 , & \xi_1 &= \qty{78}{mol} \\ \text{carbon dioxide:} \quad & 30 = 0 + \xi_2 , & \xi_2 &= \qty{30}{mol} . \end{aligned} $$
Now the other three follow. Watch the carbon monoxide: the first reaction makes it, and the second one uses it.
$$ \begin{aligned} n_{\ce{CO}} &= 78 - 30 = \qty{48}{mol} \\ n_{\ce{H2O}} &= 300 - 78 - 30 = \qty{192}{mol} \\ n_{\ce{H2}} &= 3 \times 78 + 30 = \qty{264}{mol} . \end{aligned} $$

*Second way, with the atoms.* Forget both equations. Only look at what goes in and what comes out.
$$ \begin{aligned} \text{carbon:} \quad & 100 = 22 + 30 + n_{\ce{CO}} , & n_{\ce{CO}} &= \qty{48}{mol} \\ \text{oxygen:} \quad & 300 = 2 \times 30 + 48 + n_{\ce{H2O}} , & n_{\ce{H2O}} &= \qty{192}{mol} \\ \text{hydrogen:} \quad & 1000 = 4 \times 22 + 2 \times 192 + 2 n_{\ce{H2}} , & n_{\ce{H2}} &= \qty{264}{mol} . \end{aligned} $$

*Check* with the mass, which neither way has used: 7.009 kg go in, and 7.009 kg come out.
:::

::: figure fig:rxb-reformer-sheet {fig=t1-04-reformer-sheet width=1}
The box of the example. Two streams go in, five substances leave in one pipe, and two of them were measured.
:::

::: figure fig:rxb-two-ways-one-answer {fig=t1-04-two-ways-one-answer width=1}
The same five numbers, found in two ways. On the left two extents rule everything. On the right three rows of atoms do.
:::

Both ways give the same numbers (@fig:rxb-two-ways-one-answer). This is no luck. A balanced equation keeps the atoms, so each balance with extents is an atom balance in another dress.

Which one is better? It depends on what you know.

- Take the *atoms* if you know the streams, but not what happens inside. In the example the second way never used the equations. You do not even need to know which reactions run.
- Take the *extents* if you know the reactions, and if you want to know what a change does. "What happens to the hydrogen if the second reaction runs twice as far?" is a question for the extents. The atoms cannot answer it.

## How many reactions are new? {#sec:rxb-how-many-new}

Somebody gives you a longer list for the same box, and writes a third reaction below the two:
$$ \ce{CH4 + 2H2O -> CO2 + 4H2} . $$ {#eq:rxb-third}
Is there a third extent now? Add the two equations of the example. The carbon monoxide cancels, and you get exactly this one (@fig:rxb-third-reaction-is-a-sum). It says nothing new. What the third reaction does, the first two together have already done.

::: figure fig:rxb-third-reaction-is-a-sum {fig=t1-04-third-reaction-is-a-sum width=1}
Two equations, written one below the other and added. The sum is the third equation, so it is not new.
:::

If you gave each of the three an extent, you would have three unknown numbers for two facts. You could shift 5 mol from the first two to the third, and no stream would change. No meter could ever find the difference. So before you count unknowns, count how many reactions are *new*.

Volume F1 has a rule for the largest number, and it needs only the table of the atoms (@sec:bal-independent). For the streams of a plant it reads like this.

::: theorem thm:rxb-count (How many new reactions the atoms allow)
Let $n$ substances cross the line or are made inside it, and let $r$ be the number of independent rows in the table of their atoms. Then at most
$$ n - r $$ {#eq:rxb-count}
reactions between them are independent.
:::

::: lean thm:rxb-count
**A computer checked this.** Lean checked this for each table of atoms. Independent reactions that keep all atoms are never more than $n - r$. It also checked that the number is reached: there are $n - r$ independent lists of numbers that keep all atoms. Whether such a list runs as a reaction in your box is a question for chemistry, and no computer checked it.
:::

*Independent* means: not a sum of the others. For our box the table is this one.

| | $\ce{CH4}$ | $\ce{H2O}$ | $\ce{CO}$ | $\ce{CO2}$ | $\ce{H2}$ |
| - | --: | --: | --: | --: | --: |
| C | 1 | 0 | 1 | 1 | 0 |
| H | 4 | 2 | 0 | 0 | 2 |
| O | 0 | 1 | 1 | 2 | 0 |

There are five substances and three rows. No row can be made from the others: only the hydrogen row has a number below $\ce{H2}$, and the carbon row is not a multiple of the oxygen row. So $5 - 3 = 2$ reactions are new, as we found (@fig:rxb-how-many-are-new).

::: figure fig:rxb-how-many-are-new {fig=t1-04-how-many-are-new width=1}
The table of the atoms, and the count from it: five substances, three rows, two reactions.
:::

::: example ex:rxb-how-many (Can this box be solved?)
*The question.* You know both streams that go into the box of @ex:rxb-two-reactions. How many flows of the gas that leaves must you measure? Count in both ways.

*With extents.* Five flows are unknown, and two extents. That is seven. There are five balances, one for each substance. So $7 - 5 = 2$ are free.

*With atoms.* Five flows are unknown. There are three balances. So $5 - 3 = 2$ are free.

*The answer.* You need two measurements. Both ways must give the same number, and if they do not, there is a mistake in your list.

*But not any two.* Suppose that you measure the methane and the carbon monoxide. The carbon gives you the carbon dioxide, the oxygen gives you the steam, and the hydrogen the last one. Good. Any two of the five will do here. In other boxes they may not, and then two balances say the same thing, as you saw in Chapter 3 (@sec:mbl-one-too-many).
:::

Be careful with three traps.

*The rows, not the elements.* The number $r$ counts the rows that say something new, and it can be smaller than the number of elements. Limestone splits into lime and carbon dioxide: three substances and three elements. By counting elements you would find no reaction at all. But the oxygen row is a sum of the two others, so $r = 2$, and one reaction is left (@pit:bal-count-elements).

*The largest number, not the real one.* The theorem says how many reactions the atoms *allow*. It does not say that they run. In the plant for propene in @ex:rxb-propane there are five substances and two rows, so three new reactions are allowed. We used two. If a third one runs, the atoms will not forbid it, and you need one more measurement to see it.

*What you did not list.* If a sixth substance comes out and you do not know of it, all your counts are wrong. The mass balance is your guard: it tells you that something is missing.

::: figure fig:rxb-check-count-reactions {fig=t1-04-check-count-reactions width=1}
Check question. Three equations between carbon, oxygen and its two oxides. How many of them are new?
:::

::: check chk:rxb-count
1. Answer the question of @fig:rxb-check-count-reactions.
2. Wood burns in a stove, and $\ce{CO2}$, $\ce{CO}$, $\ce{H2O}$, $\ce{O2}$ and $\ce{N2}$ come out. You know how much carbon, hydrogen and oxygen is in the wood. You do not know the reactions. Which way do you take, atoms or extents?
3. Hydrogen, oxygen and water: how many reactions are new?
4. A classmate has four substances and three extents, and finds more unknown numbers than any meter could give. What do you ask first?
:::
