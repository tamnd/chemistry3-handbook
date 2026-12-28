---
title: Three Hundred Fish on Paper
---

On the next pages lie two ponds. Each has 300 fish, and 60 of them carry a mark. You know this, because we have told you. Forget it for half an hour, and find the number of all fish from ten small nets.

**No person has done this lab yet.** A program played it 40,000 times and once with the list of digits below. The numbers for comparison are from there.

::: lab lab:inv-fish-and-beans (How many fish are in the pond?) {kind=home kit=kitchen adult=true materials="paper 3 pieces, dice 1 piece"}

You need the two printed ponds, a sheet for your notes, a pencil and one ordinary die. If you have no die, or if a small child is about, use the list of digits instead. We guess that both ponds together take half an hour.

::: safety {ghs=none}

No chemical, no heat, no lamp and no sharp tool is used, so there is no pictogram. Nothing here is radioactive. The danger is a small part.

- **Small children and animals:** a die that is swallowed can stick in the throat. No child under six and no animal is in the room, not even to look on. The die does not go into a mouth. No beans, beads, sweets or coins take the place of the die or of the printed fish.
- **The die:** one ordinary die with six sides, 12 mm or more from face to face, whole and without a battery or a magnet.
- **How to throw:** shake the die in your closed hands and let it drop from a hand's height on a cloth or a folded towel. Nobody throws it at anybody, so you need no safety glasses.
- **Count:** one die before you start, one die after each pond, one die in its box at the end. If it falls on the floor, pick it up at once.
- **Adult:** a reader under 14 plays with an adult beside.
- **Afterwards:** wash your hands with soap.
- **Throw away:** nothing. The die goes back into its box, and the sheets go to the waste paper.
- **If something goes wrong:** if somebody has swallowed the die, or perhaps has, or chokes or breathes badly, call the emergency number of your country at once. Do not wait for a sign, and do not make the person vomit [@poisoncontrolfirstaid2026]. Write the number here before you start: ______

:::

**Your forecast.** Ten nets of 36 squares will give me an answer between ______ and ______ for the pond of 300.

1. Take pond A (@fig:inv-pond-a). Throw the die twice. The first throw is the row, the second is the column. This square is your net.
2. Count all fish in the square, and count the marked ones, which are black. Write both down.
3. Do this for ten *different* squares. If a square comes a second time, throw again.
4. Add up. With $a$ fish in all ten nets and $b$ marked ones among them, the pond has about $60\,a/b$ fish.
5. The doubt: the count $b$ has a doubt of about $\sqrt{b}$. Compute the answer once more with $b + \sqrt{b}$ and with $b - \sqrt{b}$.
6. Now do the same with pond B (@fig:inv-pond-b).

**If you use the list,** read the digits from left to right, two for each square. Pond A begins at line 1, and pond B at line 2. Line 3 is for a second try.

| Line | Digits |
| ---: | :------------------------------------------- |
| 1 | 2564441316 1466466446 3541631546 1534354364 |
| 2 | 5626211232 2543133243 2652131362 2342453331 |
| 3 | 6364121564 5544536426 4413456625 3646435554 |

:::

::: figure fig:inv-pond-a {fig=p10-08-pond-a width=1}
Pond A. Black fish carry a mark. The number of the row stands on the left, the number of the column above.
:::

::: figure fig:inv-pond-b {fig=p10-08-pond-b width=1}
Pond B, with the same number of fish and of marks.
:::

If you cannot use the pictures, here are the counts. In each square the first number is for all fish, the second for the marked ones in pond A, and the third for the marked ones in pond B.

| Row | Column 1 | 2 | 3 | 4 | 5 | 6 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 8, 1, 6 | 9, 0, 4 | 9, 2, 3 | 9, 2, 0 | 8, 1, 1 | 8, 2, 1 |
| 2 | 8, 1, 6 | 9, 1, 5 | 8, 3, 5 | 8, 2, 0 | 9, 2, 0 | 9, 2, 1 |
| 3 | 9, 1, 7 | 8, 1, 7 | 8, 2, 5 | 8, 2, 1 | 9, 1, 1 | 8, 3, 0 |
| 4 | 8, 2, 0 | 9, 1, 0 | 8, 3, 0 | 8, 1, 0 | 9, 2, 0 | 8, 1, 1 |
| 5 | 8, 1, 0 | 9, 3, 0 | 8, 0, 0 | 8, 2, 0 | 8, 0, 0 | 8, 1, 2 |
| 6 | 8, 3, 0 | 8, 3, 0 | 8, 2, 0 | 9, 2, 2 | 8, 1, 1 | 8, 3, 1 |

## What came out? {#sec:inv-what-came-out}

| | Pond A | Pond B |
| --- | --- | --- |
| true number | 300 | 300 |
| two games of three give | 262 to 351 | 219 to 486 |
| with the list | 85 fish, 18 marked: 283 | 85 fish, 23 marked: 222 |
| second try, line 3 | 85 fish, 12 marked: 425 | 85 fish, 11 marked: 464 |

Ten nets on pond A bring about 17 marked fish. The root of 17 is 4, a quarter of the count, and so you would expect 300 give or take 75. The true scatter is smaller, about 45. The rule of the root is made for a few taken out of *many*. Your nets take more than a quarter of the whole pond, and so chance has less room.

The second try with line 3 went wrong for pond A as well: 425 is far off. The program says that this happens in fewer than one of twenty games. We have left it here, for such games exist, and you cannot know from one game that you are in one.

Pond B is another story. Its marked fish have stayed in their corner. The nets are the same, the formula is the same, and the answers jump between 200 and 500. *The arithmetic cannot tell you that the mixing was poor.* Only a second set of nets can. This is why a chemist who works with a marked portion shakes for long, takes two samples, and gets suspicious when they do not agree.

::: check chk:inv-pond
1. Somebody uses only five nets on pond A. Do you expect a doubt that is twice as large?
2. In pond A, nobody has told you that 60 fish are marked, only that one of five is black. What can you still say about the number of fish?
3. What in this game stands for "lost on the way", and what for "the marked portion came in too late"?
:::
