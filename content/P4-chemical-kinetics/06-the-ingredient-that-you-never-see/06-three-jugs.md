---
title: Three jugs
---

**Not yet tested by a person.** We planned this lab with a calculator. Nobody has poured this water yet, so each number that we print here is computed or invented.

## The question

Water goes from one jug through a second one into a bowl. In each turn 100 mL come into the middle jug, and you pour a *share* of what is there into the bowl. Why does the middle jug not fill up, and at which mark does it stop?

Write this down before you start: if I pour half each time, the middle jug will stop rising at about ______ mL, because ______. If I pour only a quarter each time, it will stop at about ______ mL.

::: lab lab:nev-three-jugs (Three jugs) {kind=home kit=kitchen adult=true materials="measuring-jug 2 pieces, water"}

You move one litre of cold water from a jug A through a jug B into a bowl C, in ten turns. You do it three times, each time with another share.

::: safety {ghs=none}

- **Cold water only.** Take it from the cold tap. This lab needs no warm water.
- **Jugs and bowl:** plastic and not glass, because wet hands drop things and broken glass cuts.
- **Safety glasses:** cold water from the tap needs none.
- **The floor stays dry.** Wet floors are slippery. Put a towel under the jugs, and wipe up drops at once.
- **No socket, no cable and no device** near the water. Do the lab at a kitchen table or outside.
- **Small children:** children from six years can play, with an adult at the table. No child under six stays with a bowl of water without an adult, not for a moment, because a small child can drown in shallow water. Empty the bowl as soon as you have finished.
- **Not for drinking.** Many hands were in this water.
- **Throw away:** give the water to plants or pour it down the sink. Then wash the jugs with soap.
- **If something goes wrong, call the emergency number of your country.** Write the number here before you start: ______

:::

**On the table.** Two measuring jugs with marks, a litre each, and a bowl that holds more than a litre. A is one jug, B is the other, and C is the bowl. @fig:nev-lab-three-jugs shows them.

::: figure fig:nev-lab-three-jugs {fig=p4-06-lab-three-jugs width=1}
Jug A on the left, jug B in the middle and the bowl C on the right, on a towel. The marks of B tell you the stock. A drawing.
:::

**One run.**

1. Fill A with 1000 mL of cold water. B and C are empty.
2. *In.* Pour 100 mL from A into B. The marks of A tell you when to stop. Read B and write the number down: this is "before".
3. *Out.* Take half of this number in your head, and pour from B into C until B shows it. This is "after".
4. Do steps 2 and 3 until A is empty. This takes ten turns.
5. Go on with step 3 for three more turns, with nothing coming in.
6. Pour the water of B and C back into A for the next run.

**Three runs.** Pour out a half in the first run, a quarter in the second and three quarters in the third.

**The table.** The computed numbers are for perfect hands, in mL, before and after pouring. The last column is for your first run.

| Turn | Half | A quarter | Three quarters | Yours, half |
| --- | --- | --- | --- | --- |
| 1 | 100, 50 | 100, 75 | 100, 25 | |
| 2 | 150, 75 | 175, 131 | 125, 31 | |
| 3 | 175, 88 | 231, 173 | 131, 33 | |
| 4 | 188, 94 | 273, 205 | 133, 33 | |
| 5 | 194, 97 | 305, 229 | 133, 33 | |
| 6 | 197, 98 | 329, 247 | 133, 33 | |
| 7 | 198, 99 | 347, 260 | 133, 33 | |
| 8 | 199, 100 | 360, 270 | 133, 33 | |
| 9 | 200, 100 | 370, 277 | 133, 33 | |
| 10 | 200, 100 | 377, 283 | 133, 33 | |

:::

## The analysis

1. **The stop.** At which mark did B stop rising in each run? Divide it by 100 mL. For how many turns does a drop stay in B, on the average?
2. **The flow.** How much went from B to C in turn 10? Does it depend on the share?
3. **The beginning.** Divide 100 mL by the share. After how many turns was B, before pouring, within 10 mL of this number? In which run did ten turns not suffice?
4. **The end.** In the three turns without water from A, by which factor did B fall each time?
5. **The curve.** Plot B before pouring against the turn, for the three runs, as in @fig:nev-lab-counts.

::: figure fig:nev-lab-counts {fig=p4-06-lab-counts-of-jugs width=1}
Jug B before pouring, in ten turns with water and three without. The lines are computed, and the points are an invented run with marks that a hand can read to 10 mL.
:::

**What the computed set gives.** With a half, B stops at 200 mL, with three quarters at 133, and with a quarter it is on its way to 400. In each case this is 100 mL divided by the share. The share is the chance of a drop to leave in one turn, so one divided by the share is its stay in turns: 2, 1.33 and 4. The flow into C is 100 mL per turn in the end, *whatever the share is*. In turn 10 it is 100, 94 and 100 mL.

So if somebody hides A and C from you and shows you only B, you can say nothing about the flow. And if somebody shows you only C, you can say nothing about the share.

**What the data cannot tell.** Water has no molecules with a choice. You decided the share, and you poured it. The game shows what follows from the rule "a fixed share leaves in each turn", and it does not show that molecules obey this rule. That comes from other measurements, as in P2.

**What your data rule out.** That the middle jug stays low because little water goes through it. A whole litre did.

## It did not work?

These are the causes that we expect. No reader has sent a result yet.

- **B climbs and climbs.** You poured a fixed amount in place of a share. Read the mark each time, and take the share of *this* number.
- **B jumps up and down around its stop.** The marks are 50 mL apart, and you read between them. This is normal. A reading that is 10 mL off is forgotten after a few turns, because only a share of the error stays.
- **A is empty too early.** Then the 100 mL were too much. Measure them with the marks of B.

## Change one thing

- **A way back.** In each turn pour a quarter of B into C and a quarter of B *back into A*. Where does B stop now, and how much reaches C in a turn? Compare with the run of a half.
- **A source that dries up.** Let A give a tenth of its content in each turn, and not a fixed 100 mL. This is order one. Does B stand still? Is it still true that B is small?
- **A bad guess.** Let another person look only at C and guess your share. Can they do it from the first three turns? Why not from the last three?
