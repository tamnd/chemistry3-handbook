---
title: One blind hand
---

**Not yet tested by a person.** We planned this lab on paper. No person has picked a bean for it yet, and the counts that we print here are invented.

## The question {#sec:hid-one-blind-hand}

A hand with closed eyes picks beans from a tray, one at a time. Put twice as many beans on the tray. Does the hand pick twice as many? Write down your guess: with 80 beans on the tray the hand picks ______ times as many as with 3 beans.

In ecology the same question is asked about an animal that hunts. With twice as much prey around it, does it eat twice as much? One of the answers, the disc equation of Holling, has the same form as the law of an enzyme [@wikipediafunctionalresponse2026]. Here the hand stands for A, and the beans stand for B.

::: lab lab:hid-one-blind-hand (Does a hand get full?) {kind=home kit=kitchen,measuring materials="dry-beans 40 g"}

Two people need about 30 minutes, and one of them is an adult. One of you picks, and the other one is the clock and puts the beans back.

::: safety

Read this first. Nothing here is hot, sharp or wet, but beans are small, and a floor with beans on it is a place to fall.

- **Who is there:** no child under six years and no pet is in the room, because a bean can block the breath or get stuck in a nose or an ear.
- **The place:** you both sit at a table. The eyes are closed only while the hand picks.
- **Eyes:** you need no safety glasses, because nothing flies, splashes or breaks.
- **The beans:** dry soybeans or other dry beans, but no kidney beans, because raw ones are poisonous. No bean goes into a mouth, and nobody cooks or eats the beans afterwards.
- **The floor:** a bean that falls is picked up before anybody stands up.
- **Hands:** wash them at the end.
- **Throw away:** count the beans at the beginning and at the end. Then they go into the waste bin.
- **If something goes wrong:** a bean in the nose, in the ear or in the throat is a case for a doctor. Call the emergency number of your country. Write it here before you start: ______ The poison centre has the number ______

:::

**On the table.**

| Thing | What to look for |
| --- | --- |
| Tray with a rim | about as large as a sheet of A3 paper, with a cloth in it, so that beans do not roll |
| 80 dry beans | all of one kind; counters of paper, 1 cm wide, do as well |
| Two small bowls | one for the beans that wait, one beside the tray |
| Phone with a stopwatch | it lies on the table |
| Paper and pencil | a table with the number on the tray and the number picked |

::: figure fig:hid-lab-blind-hand {fig=o3-05-lab-blind-hand width=1}
The places. The hand moves between the tray and the bowl. The second person takes one bean out of the bowl for each bean that comes in, and puts it back on the tray.
:::

**The runs.**

1. Put 12 beans on the tray and spread them. The picker sits down and closes the eyes.
2. At "now" the picker feels with *one fingertip* for a bean, picks it up, puts it into the bowl and comes back for the next. Only one bean at a time.
3. The second person counts, and each time puts another bean on an empty place of the tray. So the number on the tray stays the same.
4. At "stop", after 30 seconds, write the count down. Open your eyes and rest.
5. Do the same with 50, 3, 80, 6 and 25 beans on the tray. This order is mixed on purpose, so that practice does not look like a law.
6. Go through all six once more, in another order, and take the means.

**One run more.** Put all 80 beans into a *bowl*, where the hand finds one at once. How many seconds does the hand need to move 20 beans, one at a time? Divide by 20. Keep this number for later, and do not look at it while you draw.

:::

## What you see, what the particles do, what the symbols say

**You see:** with few beans the hand spends its time looking. With many beans it spends its time carrying, and the count hardly rises any more.

**The particles:** a hand that carries a bean cannot look for another one. It is "in a pair". With few beans nearly all of its time is free, and with many beans nearly none.

**The symbols:** let $D$ be the number on the tray, $T$ the time and $h$ the time for carrying one bean. If a free hand finds beans at the rate $aD$, the count is
$$ N = \frac{aDT}{1 + ahD}. $$ {#eq:hid-hand}

That is @eq:hid-bend with other letters. The ceiling is $T/h$, and the half point is $1/(ah)$. One thing is different: the hand comes back after each bean. So it is more like an enzyme than like a molecule of A, which is gone after one time.

## The analysis

::: figure fig:hid-lab-ticket-graph {fig=o3-05-lab-ticket-graph width=1}
Left: invented counts with a curve drawn by eye. Right: an empty graph for yours.
:::

1. Draw the count against the number on the tray. Draw a smooth curve by eye.
2. Guess the ceiling, take half of it, and read the half point.
3. The ceiling is $T/h$. Compute $h$ from it.
4. Now look at the one run more. It gave $h$ in another way.

| | Invented | Yours |
| --- | --- | --- |
| Picked in 30 s with 3, 6 and 12 on the tray | 5, 8, 14 | |
| Picked in 30 s with 25, 50 and 80 on the tray | 18, 24, 25 | |
| Ceiling, by eye | 30 | |
| Half point, by eye | 15 beans | |
| Time for one bean, from the ceiling | 1.0 s | |
| Time for one bean, from the bowl | 1.1 s | |

With 80 beans the invented hand picked five times as many as with 3, and not twenty-seven times. The last two rows are the best part. The curve claims that there is a hidden time of one second. The bowl measures this time without the curve. If they agree, your model has passed a test that it could have failed. In a flask this is the independent start of @sec:hid-start-in-the-middle.

**What you cannot see.** The graph does not tell you *what* takes the second. Is it the grip, the way to the bowl or the way back? A film would show it. And if the counts were made by a hand that gets tired with many beans, the graph would bend as well.

## It did not work?

- *The counts jump about.* With 5 beans in 30 seconds one bean more or less is 20 %. Pick for 60 seconds at the two smallest numbers and halve the counts.
- *There is no ceiling.* The hand still finds faster than it carries. Move the bowl a little further away.
- *The last count is lower than the one before.* The picker is tired, or takes two beans and drops one. Rest, and do it again.
- *The hand remembers the places.* Let the second person put the new beans on other places.

## Change one thing

- Move the bowl to twice the distance. Which of the two numbers must change, the ceiling or the start of the curve? Write it down first.
- Put 25 paper counters that nobody wants among the beans. The hand has to feel them and let them go. This is a dead end. What does it do to the ceiling?
- Change the picker. Do two people have the same half point?
