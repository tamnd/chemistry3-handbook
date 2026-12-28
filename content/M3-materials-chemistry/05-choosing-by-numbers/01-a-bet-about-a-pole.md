---
title: A bet about a pole
---

Before the two friends cut anything, a neighbour comes by and asks the only question that matters. "What do you mean by *lighter*?"

They look at each other. Any pole can be made lighter. You take a thinner one. A knitting needle is lighter than both of their poles, and it is no good. So the sentence "whose pole is lighter" is only half a sentence. The other half is: *and it still does the job*.

## Four lines {#sec:idx-four-lines}

What is the job? It takes four lines to write it down, and they are the same four lines for each part of each machine.

*Function.* What does the part do? The pole lies on two supports and carries a load in the middle.

*Limit.* What must be kept, whatever happens? The supports are 50 cm apart, the load is 100 N, and the pole may bend by 10 mm at most. No material gets a discount here. A pole that bends by 12 mm is out, even if it weighs nothing.

*Aim.* What do you want as much of as you can get, or as little? The mass, as small as possible.

*Free.* What may you still choose? The material. And one thing more, which is easy to forget: the *thickness*. Nobody has said how thick the pole is.

::: figure fig:idx-four-lines {fig=m3-05-what-may-change width=1}
The job in four lines. Three things are fixed. One size is free, and this chapter lives on it.
:::

Do you see the difference between a limit and an aim? A limit is a door. You are through, or you are not. An aim is a hill. You can always go a step higher. People who mix them up write "as light and as stiff as possible", and nobody can build that, because the two pull in different directions. Say how stiff it must be. *Then* ask for the lightest.

## What the free size does {#sec:idx-free-size}

Now look at the bet again with the fourth line in your hand. The first friend compared steel with pine as if both rods had the same thickness. In that case steel bends less, by far. But nobody asked for the same thickness. The pole of pine may be thicker, and it will be. The question is whether it must be so thick that it loses the advantage of a light material.

So there are two things that work against each other. Pine needs *more volume*. And each cubic centimetre of it weighs seventeen times less than one of steel. Which of the two is larger you cannot see by looking at the numbers. You must know how fast a pole gets stiffer when it gets thicker.

Let us give this stiffness a number. When a load $F$ bends a part by the distance $\delta$, the *stiffness of the part* is

$$
S = \frac{F}{\delta}.
$$ {#eq:idx-stiffness}

For our pole it must be at least $S = \qty{100}{N}/\qty{0.010}{m} = \qty{1.0e4}{N/m}$.

Please keep two things apart. The modulus $E$ belongs to steel. The stiffness $S$ belongs to *this* pole, with its length and its thickness. A thick rubber block can be stiffer than a thin wire of steel.

::: example ex:idx-lamp (Four lines for a wire)
*A lamp hangs on a wire of 2 m. The lamp has a mass of 3 kg, and the wire shall get longer by 0.2 mm at most, so that the lamp stays level with its neighbours. Write the four lines, and compute $S$.*

*What you know.* The wire is pulled along its length. Nothing bends.

*Plan.* Go through the lines one after the other. Then divide the force by the stretch.

*Do.*

- Function: hold a lamp, in a pull.
- Limit: a length of 2 m, a load of $3 \times 9.81 = 29.4$ N, a stretch of at most 0.2 mm.
- Aim: here we have to ask the owner. Little mass? Then we go on as in the bet. Little money? Then the price per kilogram comes into the game (@sec:idx-price).
- Free: the material and the section of the wire.

$$S = \frac{\qty{29.4}{N}}{\qty{2e-4}{m}} = \qty{1.5e5}{N/m}$$

*Look back.* The wire needs fifteen times the stiffness of our pole. Is it therefore a thick thing? No. In a pull a thin wire is already stiff, and bending is what makes a thin thing weak. You know it from a ruler: try to stretch it, and then bend it.
:::

::: check chk:idx-lines
1. "The bicycle must be as light as possible and as strong as possible." Which of the two would you turn into a limit, and what do you need to do it?
2. A friend says: "Diamond has the largest modulus of all. So a pole of diamond is the stiffest pole." What has he forgotten to say?
3. A shelf is too thick for the room. The carpenter may not change the thickness, but the depth. What is the free size now?
4. Two poles of the same length bend by 10 mm. One carries 100 N and the other one 300 N. What are their stiffnesses?
:::
