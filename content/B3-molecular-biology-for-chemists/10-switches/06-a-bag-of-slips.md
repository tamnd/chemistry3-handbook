---
title: A bag of slips
---

**Not yet tested by a person.** The numbers come from the rule of chance and from a program. No person has done this lab yet.

::: lab lab:swi-bag-of-slips (A bag of slips) {kind=activity materials="paper 2 pieces" kit=kitchen adult=true}

**The question.** A cell has 1, 3 or 10 repressors, and one good place among many poor ones. How often is the good place taken, and what changes when a small molecule sits in the pockets? I expect that with three repressors it is taken in ______ of 30 rounds.

::: safety
- *Scissors* cut. A child cuts only beside an adult, and nobody walks with open scissors.
- *No child under six years and no animal* is in the room, for the slips are small enough to swallow. Count them before you begin and once more at the end. There must be 39.
- *Use a bag of cloth or a large envelope*, and no plastic bag. A plastic bag over the face can suffocate a child.
- *Afterwards* the paper goes into the paper bin.
- *Call the emergency number at once* when somebody chokes or cannot breathe. Write it here before you start: ______
:::

You need two sheets of paper, scissors, a pencil, a bag of cloth or a large envelope, and a second person. One of you draws and the other one writes. The lab takes about 45 minutes.

**The slips.** Cut 39 slips of the same size. Write *any place* on 29 of them and *the place* on 10. Fold each one once in the middle, with the words inside. The slips are the places of the DNA. We need more than one slip for the good place, because a repressor goes there more easily than to any other.

**The steps.**

1. Put all 39 slips into the bag and shake it.
2. Draw one slip, read it, fold it, put it back and shake. This was the first repressor.
3. Go on until you draw *the place*. Write down the number of this draw. If ten draws bring only *any place*, write "none". That is one round.
4. Play 30 rounds.
5. Now comes the small molecule that opens the switch. It sits in nine of ten repressors, and they do not hold any more. Instead of changing the draws, take nine of the ten slips *the place* out of the bag and lay them aside. There are 30 slips in the bag now.
6. Play 20 more rounds.
7. Count the slips, and put the scissors away.
:::

::: figure fig:swi-bag {fig=b3-10-bag-of-slips width=1}
The bag, and what a round tells you. The first good slip came with the fourth draw. So the place is free in a cell with three repressors, and taken in a cell with ten.
:::

## Compare {#sec:swi-bag-compare}

*One round answers three questions.* A round with the number 1 is a round in which one repressor was enough. A round with a number up to 3 is taken for a cell with three repressors. Each round with any number is taken for a cell with ten. So count three times:

| Number of repressors | Count the rounds with | Expected without sugar | Expected with sugar |
| ---: | --- | ---: | ---: |
| 1 | the number 1 | 26 percent | 3 percent |
| 3 | 1, 2 or 3 | 59 percent | 10 percent |
| 10 | any number | 95 percent | 29 percent |

*Where do the numbers come from?* One draw misses with the chance $29/39$. Ten draws in a row miss with $(29/39)^{10} = 0.05$. The rest is 95 percent. With the sugar one draw misses with $29/30$, and $1 - (29/30)^{10} = 0.29$.

*Do not expect a perfect match.* With 30 rounds a share near one half scatters by about 9 percent. If you have 15 rounds in place of the 18 expected, your lab went well.

Draw both sets of three points on one sheet, with the number of repressors to the right. Look at the last column. *Ten repressors with the sugar hold the place about as often as one without it.* The sugar takes no repressor away. It takes away their grip.

## What this lab leaves out {#sec:swi-bag-leave-out}

*The place can be hit twice.* In one round two draws could both bring *the place*, if you went on. In a cell only one repressor fits. If one counts the states as in @law:swi-shares-from-weights, the weight is $n \times 10/29$, and the shares are 26, 51 and 78 percent. For one repressor there is no difference. For many the bag is too kind.

*The numbers are small.* A cell has 4.6 million poor places, and the good one is millions of times better than one of them. In the bag it is 29 to 10. The ratio is the same as in a cell with about $14\,RT$ (one repressor has the weight $10/29 = 0.34$ here and 0.26 there).

*There is no time in the bag.* Each round is a new cell. In a real one the repressor that sits stays for minutes, and the next moment looks much like this one.
