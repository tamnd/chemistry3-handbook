---
title: Solve a loop
---

A loop looks as if it had no beginning. To know what enters the reactor, you need the recycle. To know the recycle, you need what leaves the reactor. And to know that, you need what enters it. Where do you start?

You start at the line that the loop does not cross.

## The line that opens first {#sec:rec-line-that-opens}

::: figure fig:rec-line-that-the-loop-does-not-cross {fig=t1-05-line-that-the-loop-does-not-cross width=1}
The line round the whole plant. The fresh gas, the ammonia and the thin stream that leaves cross it. The recycle does not, although it is the largest of all.
:::

In @fig:rec-line-that-the-loop-does-not-cross three streams cross the line: the fresh gas goes in, the ammonia and stream 6 go out. The recycle runs in its circle and never touches the line. So for this account it does not exist. You can find out what the plant makes in a day without any idea of what goes round.

Let us count, as in Chapter 3. The fresh gas is known. The ammonia is one unknown number. Stream 6 has three substances. If somebody tells us its share of argon, and if nitrogen and hydrogen stand in it as one to three, then only its size is unknown. So there are two unknown numbers: the ammonia and stream 6. The balances are that of the argon and that of the nitrogen atoms. Two and two, so nothing is free.

What do we know about the hydrogen atoms? Nothing new. In the feed there are three hydrogen molecules for one nitrogen molecule, and in ammonia it is the same. So the balance of hydrogen is the balance of nitrogen multiplied by a number. It is a copy.

::: figure fig:rec-free-count-of-the-loop {fig=t1-05-free-count-of-the-loop width=1}
What is free at each line. The number in the ring says how many numbers are missing there. Only the line round the whole opens at once.
:::

@fig:rec-free-count-of-the-loop has the count at each point. Round the reactor you would need the stream that enters it. At the mixing point you would need the recycle. Only the large line has a zero. After it has opened, the reactor opens, then the box that parts, then the split.

## Nine lines {#sec:rec-nine-lines}

::: figure fig:rec-loop-table {fig=t1-05-loop-table width=1 interactive=rec-nine-lines}
All seven streams of the loop, in moles for 100 mol of fresh gas. In the moving version the sheet fills line by line.
:::

::: example ex:rec-loop (The ammonia loop in nine lines)
*The question.* The fresh gas has 24.75 percent of nitrogen, 74.25 percent of hydrogen and 1.00 percent of argon. In each pass 20 percent of the nitrogen and of the hydrogen react. All the ammonia is taken out. In the gas that leaves the loop 10 percent may be argon. How much ammonia does the plant make, and how much gas goes round? The composition is the one of @ex:ucf-loop-gas. All numbers are ours.

*Basis:* 100 mol of fresh gas. We write "reactants" for nitrogen and hydrogen together, one to three. The equation is N₂ + 3 H₂ → 2 NH₃, so 4 mol of reactants give 2 mol of ammonia.

*Round the whole.*

1. Argon in: 1.00 mol. It leaves only with stream 6, and there it is 10 percent. So stream 6 is $1.00/0.10 = 10.0$ mol.
2. In these 10.0 mol there are 9.0 mol of reactants.
3. The feed has 99.0 mol of reactants. Used up: $99.0 - 9.0 = 90.0$ mol.
4. Ammonia: half of it, 45.0 mol.

*Round the reactor.*

5. The 90.0 mol are 20 percent of what enters: $90.0/0.20 = 450$ mol of reactants before the reactor.
6. After the reactor $450 - 90 = 360$ mol are left.

*Where the product is parted, and at the split.*

7. These 360 mol are 90 percent of stream 5, because the split does not change the composition. So stream 5 is $360/0.90 = 400$ mol, and 40 mol of it are argon.
8. Recycle: $400 - 10 = 390$ mol.

*Of the whole plant.*

9. It has used $90.0/99.0 = 90.9$ percent of its reactants.

*Check at the mixing point,* which we have not used. The recycle has 351 mol of reactants and 39 mol of argon. The fresh gas brings 99 and 1. Together this is 450 and 40, in all 490 mol. Line 5 said 450. It agrees.
:::

It took nine lines, and none of them was hard. Did you see that the recycle came nearly last? A beginner writes a letter for the recycle in the first line and carries it through the whole page. If you wait, it comes by itself.

A second check comes free. In @eq:rec-rounds the share that comes back is $r = 390/400 = 0.975$. We computed this case in Section 5.2, and the result was 0.909. It is the same.

::: figure fig:rec-mixing-point {fig=t1-05-mixing-point width=1}
The mixing point, row by row. In each row the fresh gas and the recycle add up to what enters the reactor.
:::

@fig:rec-mixing-point is worth a minute. The fresh gas has 1 percent of argon, and the recycle has 10. The mixture has 8.2 percent. So the reactor never sees the gas that you buy. It sees what the loop has made of it.

## The same gas, once {#sec:rec-same-gas-once}

::: example ex:rec-no-recycle (What if nothing comes back?)
*The question.* The same 100 mol go through the same reactor once, and then they leave. How much ammonia is it?

*Round the reactor.* 20 percent of 99.0 mol react, 19.8 mol. They give 9.9 mol of ammonia.

*Compare.* With the loop it was 45.0 mol. The loop makes $45.0/9.9 = 4.5$ times as much from the same gas, with the same reactor share.

*What it costs.* 490 mol enter the reactor and not 100. So the reactor, the pipes and the pumps are nearly five times as large.
:::

No gas has been made in the loop. The plant with the loop uses 90.0 of 99.0 mol, and the one without it uses 19.8 and sends 79.2 away. The loop gives the molecules more chances, and nothing else.

::: example ex:rec-luck (When the way is not so straight)
*The question.* The plant has the same feed. This time you do not know the share of argon in stream 6. You know that 1 part of 40 of stream 5 leaves. Can you still go line by line?

*Try it.* Round the whole you do not know the size of stream 6, and you do not know its share of argon either. One number is free. Round the reactor nothing is known. No line opens at once.

*A way out.* Look at each substance by itself. For the argon, each round brings 1 mol, and 1 part of 40 leaves. At rest $n/40 = 1$, so 40 mol of argon enter the reactor. For the reactants, @eq:rec-rounds gives 90.0 mol. It is the same plant, and we found it by a trick.

*Look back.* This works because each substance goes its own way: a fixed share reacts, and a fixed share leaves. If the share of the reactor depends on the argon, the trick is gone. Then you guess what comes back, go once round, and improve your guess. Chapter 11 does that with a program.
:::

A loop that opens line by line is luck, or good planning by the person who wrote the task. Be glad when you have it, and count before you trust it.

::: figure fig:rec-check-start-where {fig=t1-05-check-start-where width=1}
Check question. Three loops with the numbers that are known. At which line do you start in each of them?
:::

::: check chk:rec-solve
1. Answer the question of @fig:rec-check-start-where.
2. In @ex:rec-loop somebody finds 440 mol for the recycle and says: "More goes round than comes in. That cannot be." Which part is right, and which part is wrong?
3. Add up all streams that cross the large line of @ex:rec-loop in moles. 100 mol come in. How many go out, and why is that no mistake?
4. Which of the nine lines change if the reactor uses 25 percent in each pass, and which ones stay?
:::
