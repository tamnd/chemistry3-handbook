---
title: Count squares, throw a die
---

**Not yet tested by a person.** The answers of both labs were computed. If you do one of them, tell us how far you were from the numbers.

Both labs need only paper, a pencil and one die. In the first one your pencil builds a tank and a tube. In the second one you are the stirrer.

::: lab lab:tnk-counted-squares (How large is an area?) {kind=activity materials=none}

You need a sheet with squares, a ruler and a pencil. Copy the two curves from @fig:tnk-lab-squares, or draw them from the table. The head of the table is the conversion, and rows 1 and 2 are $c_0/r$ for the two curves.

| $X$ | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 1 | 1.00 | 1.11 | 1.25 | 1.43 | 1.67 | 2.00 | 2.50 | 3.33 | 5.00 | 10.0 |
| 2 | 10.0 | 5.85 | 4.46 | 3.86 | 3.62 | 3.64 | 3.91 | 4.57 | 6.10 | 11.0 |

One square is 0.1 wide and 1 high. So it stands for 0.1 of the time unit.

**Guess first.** How many squares has a tank on curve 1 that goes to 0.8, and how many has the tube? Write down two numbers.

**Curve 1.** Draw the rectangle of a tank that goes to 0.5, and count its squares. Then count the squares under the curve up to 0.5. Two halves are one square, and a piece that is less than a half goes together with another small piece. Do the same for 0.8 and for 0.9.

**Curve 2.** Go to 0.8 with one tank, and then with one tube. Now cut: a tank goes to 0.4, and a tube goes on from there to 0.8.

**Look for a better cut.** Move the cut to another place. Can you save a square?
:::

::: figure fig:tnk-lab-squares {fig=t6-01-lab-squares width=1}
Two curves for the pencil. Curve 1 is a reaction of first order. Curve 2 is one that makes its own helper, with a tenth of the helper in the feed. Both are computed.
:::

## What you should find {#sec:tnk-squares-find}

Cover this part until you have your numbers.

| Vessel | to 0.5 | to 0.8 | to 0.9 |
| :-- | --: | --: | --: |
| curve 1, tank | 10 | 40 | 90 |
| curve 1, tube | 6.9 | 16 | 23 |
| curve 2, tank | 18 | 49 | 99 |
| curve 2, tube | 24 | 37 | 45 |

*With the cut at 0.4* the tank of curve 2 has 14.5 squares and the tube 16.8. The sum is 31, less than either vessel needs by itself. The best cut is at 0.44. It saves a tenth of a square, and no pencil can see this.

*How exact are you?* A careful counter is right within one or two squares. That is 5 or 10 percent, and in the first week of a project nobody knows a rate better than that.

*It did not work?* If the tube of curve 1 has more squares than the tank, you counted down to the wrong line. The area goes down to the axis, and not only to the lowest point of the curve. If the tube behind the cut has 37 squares, you started at 0 and not at the cut.

::: lab lab:tnk-a-die-for-a-vessel (Who gets out of the tank?) {kind=activity materials="paper 1 piece, dice 1 piece" kit=kitchen}

**The question.** Thirty molecules of A go through a tank, and thirty through a tube. How many of them react in each? I expect ______ and ______.

::: safety
- *No child under six years and no animal* is in the room, because a die can be swallowed or block the breath. It does not go into a mouth.
- *Use a whole die* that is 12 mm wide or more, with no loose part, no magnet and no battery in it. Count it before and after, and put it away.
- *Call the emergency number at once* when somebody chokes or cannot breathe. Write it here before you start: ______
:::

**The tank.** Take one molecule after the other. Throw for it until its story ends.

- 1 or 2: it reacts. Make a stroke under *reacted*.
- 3: the stream carries it out before it could react. Make a stroke under *washed out*.
- 4, 5 or 6: it stays in the tank. Throw again.

Do this for 30 molecules.

**The tube.** Here nobody is washed out early. Each molecule gets five rounds, and then it is at the end.

- 1 or 2: it reacts. Make a stroke, and take the next molecule.
- 3: this does not count. Throw again in the same round.
- 4, 5 or 6: the round is over, and nothing happened.

A molecule that is still A after five rounds goes under *not reacted*. Do this for 30 molecules too.
:::

No die in the house? Take these throws, made by a program. Read them line by line, first for the tank and then for the tube.

24231 33555 33226 23411 32531

16234 23534 45253 11262 26535

12244 12625 62665 12414 32665

63631 65544 33436 56355 16123

26115 31251 62126 46166 66451

## Who had the better vessel? {#sec:tnk-die-find}

*In the tank* a story ends with 1, 2 or 3. Two of these three endings are a reaction, so you expect 20 of 30. This is the $2/3$ of a stirred tank with two chances (@ex:tnk-the-test), and you did not solve any equation.

*In the tube* a round has five possible throws, and two of them are a reaction. After five rounds the share $0.6^5 = 0.078$ is still A. You expect 28 of 30.

*Your numbers will differ.* In nine games of ten the tank gives between 16 and 24, and the tube 26 or more. The printed throws give 18 and 26. Put the strokes of three people together, and you have 90 molecules: about 60 against about 83.

*Why 0.92 and not 0.865?* Five rounds with 0.4 chances each are two chances, as in the pipe of the opening. But your rounds are coarse. In a round of the die the rate stays as it was at the start of the round. This is the first row of the table in @ex:tnk-tube-in-ten-steps, with five wide slices in place of ten thin ones. A die with a hundred sides and many short rounds would come near to 0.865.

*Look at the stories.* In the tank you met a molecule that went out at the first throw, and perhaps one that stayed for seven throws. Write down the longest story. In Chapter 7 the lengths of these stories get a name and a curve.

## Change one thing {#sec:tnk-die-change}

Play the tank again, and let the 2 also mean *stays*. Now only the 1 is a reaction. How many chances does the tank give now, and how many molecules do you expect? Think first, and then throw. The answer is in @eq:tnk-tank-first, with one chance.
