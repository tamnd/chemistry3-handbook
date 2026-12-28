---
title: Hop along the Wall
---

**A lab on paper.** You need two sheets of paper and a pencil. The chance numbers are printed below. No person has done this lab yet. A program has done both runs.

## The question {#sec:edg-hop-question}

*Can you tell a strong hold from a weak one by looking at one atom? And at ten?*

Your channel has 30 places in a row. The gas pushes to the right. An atom starts to the left of place 1, at zero. In each turn it may sit still, hop one place on, or decay. The strength of the hold decides how often it sits. The decay does not care about the hold: it comes in one turn of ten, always.

| Digit | Strong hold | Weak hold |
| --- | --- | --- |
| 0 | the atom decays: mark the place | the atom decays: mark the place |
| 1, 2, 3 | hop one place on | hop one place on |
| 4 to 9 | sit | hop one place on |

Table: The rules. One digit is one turn.

::: lab lab:edg-hop-along-the-wall (Hop along the wall) {kind=home kit=kitchen materials="paper 2 pieces"}

::: safety {ghs=none}

Paper and a pencil are all that you use. Nothing here is radioactive, and there is no chemical, no heat and no sharp tool, so there is no pictogram.

- **Eyes:** safety glasses are not needed, for nothing can splash or fly.
- **Only paper and a pencil.** The digits are printed. No beans, beads, sweets or coins take the place of the pencil mark.
- **Small child, animal:** no child under six and no animal is in the room. Paper and pencil do not go into a mouth.
- **If something goes wrong:** when somebody chokes or cannot breathe, call the emergency number of your country at once. Write it here before you start: ______.
- **Throw away:** the sheets go into the bin for waste paper.

:::

1. *Draw.* On each sheet draw a row of 30 boxes and number them. Write "strong" on one sheet and "weak" on the other.
2. *Guess.* How far does an atom with a strong hold get on average? And one with a weak hold? Write both numbers down.
3. *Strong hold.* Read the digits of list A, one after the other. Follow the first atom with your pencil until a 0 comes. Make a cross in its box. The next digit belongs to the next atom, and it starts at zero again. An atom that decays before its first hop gets a cross to the left of box 1. Stop after ten atoms.
4. *Weak hold.* Do the same with list B on the other sheet.
5. *One atom.* Close your eyes and put a finger on one cross of each sheet. Which one got further? Do this ten times.
6. *Ten atoms.* Compute the mean place of the ten crosses on each sheet.
7. *Turn it round.* Somebody shows you one cross in box 4. Which hold was it? Write down how sure you are.

:::

| Row | | | | | | |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | 43181 | 58445 | 70882 | 20427 | 93222 | 83260 |
| A2 | 38593 | 49346 | 58375 | 29969 | 74382 | 95848 |
| A3 | 89201 | 69400 | 20846 | 64456 | 20831 | 91504 |
| A4 | 85882 | 46898 | 72488 | 57812 | 02183 | 78021 |

Table: List A, for the strong hold.

| Row | | | | | | |
| --- | --- | --- | --- | --- | --- | --- |
| B1 | 96733 | 06179 | 19983 | 14291 | 09506 | 13135 |
| B2 | 53429 | 15957 | 56002 | 73873 | 66537 | 48904 |
| B3 | 65143 | 72696 | 76353 | 93447 | 37697 | 02174 |
| B4 | 14139 | 85094 | 94848 | 10707 | 55805 | 99457 |

Table: List B, for the weak hold.

A test for list A: the first 0 is the twelfth digit, and the first atom ends in box 3.

## What we found {#sec:edg-hop-found}

Do your own work first.

| Atom | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Strong hold | 3 | 2 | 7 | 8 | 1 | 0 | 1 | 1 | 3 | 4 | 3.0 |
| Weak hold | 5 | 14 | 2 | 18 | 0 | 14 | 26 | 11 | 8 | 1 | 9.9 |

Table: The places of the ten atoms in the two runs of the program.

*The means are far apart.* An atom has nine turns before its decay, on average. With the weak hold it hops in each of them, so the mean should be 9. With the strong hold it hops in three of nine, and the mean should be 3. The two runs gave 9.9 and 3.0.

*Single atoms are mixed up.* The atom that got furthest with the strong hold reached place 8. Four of the ten atoms with the weak hold did not get past place 5. We let the program play 20,000 more pairs of atoms. In three of ten pairs the atom with the *strong* hold came as far as the other one or further. With groups of ten the mean pointed the right way in 98 of 100 cases.

*And one cross in box 4?* It fits both. You need more atoms, or a second kind of clue.

## What the paper cannot show {#sec:edg-hop-not}

A real atom does not hop once in a tenth of its life. It touches the wall tens of thousands of times. In the real channel the wall gets colder, and an atom that comes far is held better there. In your channel all boxes are alike. That is why your weak atoms are spread over the whole channel, while three atoms of flerovium were caught in two neighbouring counters.

## Change one thing {#sec:edg-hop-change}

Make the channel cold: from box 15 on, use the rule for the strong hold for both kinds of atoms. Play list B again. Do the crosses move together? Then ask yourself which channel tells you more about the hold, the warm one or the cold one.
