---
title: Plan a Morning
---

A portion of fluorine-18 is there at seven in the morning. Five examinations wait, and each of them needs a certain share *at its own hour*. In which order do they fit?

**Not yet tested by a person.** We computed all 120 orders with a program. All numbers are invented and given in parts, not in becquerels.

::: lab lab:pet-plan-a-morning (Plan a morning) {kind=home kit=kitchen adult=true materials="paper 2 pieces"}

You need two sheets of paper and a pencil. We guess that it takes half an hour.

::: safety {ghs=none}

Paper and a pencil are all that is used: no radioactive material, no chemical, no heat, no blade. So there is no pictogram.

- **Slips:** fold the paper and tear it into five slips, each as large as a playing card or larger. Nobody uses scissors or a knife.
- **Small children and animals:** paper that is chewed can stick in the throat. No child under six and no animal is at the table.
- **Adult:** a reader under 14 works with an adult beside.
- **Glasses:** nothing can fly or splash, so you need no safety glasses.
- **Afterwards:** count five slips.
- **Throw away:** all paper goes into the waste paper.
- **What the numbers are not:** the parts are invented. They say nothing about a real examination, and no order found here is a reason to move, to ask for or to leave out an appointment. Such questions go to the people who treat you.
- **If something goes wrong:** if somebody chokes or breathes badly, call the emergency number of your country at once. Write the number here before you start: ______

:::

::: figure fig:pet-sheet-morning {fig=p10-13-sheet-for-a-morning width=1}
The five slips and the table of the morning. Copy both. The factor under an hour says how many parts must be there at seven, so that one part is left at that hour.
:::

**The rules.** The portion has 100 parts at seven. There is one examination at each hour from eight to twelve. A needs 16 parts at its hour, B needs 11, C 6, D 4 and E 2. What is not used goes on decaying.

**Your forecast.** The best order begins with ______. The worst order needs ______ times as much as the best one.

**What you do.**

1. Test one factor. The half-life is 110 minutes. How many half-lives lie between seven and nine? Which factor follows from this?
2. Lay the slips on the hours in the order A, B, C, D, E. Multiply the parts of each slip by the factor of its hour, and add up the five numbers.
3. Do the same for the order E, D, C, B, A.
4. Change two neighbours in your first order. How much more do you need? Look for all orders that get along with 100 parts.
5. Now E must come first, because this person has to travel home. Can the other four still fit?
6. The car with the portion is an hour late. The portion still has 100 parts at seven, but the hours are now nine to one o'clock. Who has to wait for another day?

:::

## What came out? {#sec:pet-morning-came-out}

*Step 1.* From seven to nine there are 120 minutes, or 1.09 half-lives, and $2^{1.09} = 2.13$.

| Order | Parts needed at seven |
| :------------------------------ | ---: |
| A, B, C, D, E | 97.0 |
| A, B, D, C, E | 99.9 |
| E, D, C, B, A | 186.6 |
| E, A, B, C, D | 125.2 |

: Some of the 120 orders. Only the first two get along with 100 parts.

*Large needs come first.* The factor grows with the hour, so the large number should meet the small factor. Take two neighbours, of which the later one needs more. If they change places, the sum always gets smaller. So the best order goes from the largest need to the smallest, and no other argument is needed. The worst order is the reverse, and it needs nearly twice as much.

*A wish costs something.* With E in front the best order needs 125 parts. So 100 parts are not enough, and somebody has to wait. The sum does not say who. In a real hospital the question *who is most ill, who comes from far away, who may not eat for so long* counts for more than the best sum.

*An hour late.* Now all five need 142 parts, since each factor is 1.46 times as large. Three sets of four still fit: without C they need 99.9 parts, without B 84.3 and without A 73.7. Without D or without E it is too much. So the late car costs one examination at least, and again the numbers do not say which.

::: check chk:pet-morning
1. Somebody says: "A needs 16 parts at any hour, so the order cannot matter." What is wrong?
2. Somebody has a nuclide with a half-life of seven days in place of 110 minutes. How much does the order matter then?
3. In step 6 the portion has 100 parts at seven. How many are there at nine?
:::
