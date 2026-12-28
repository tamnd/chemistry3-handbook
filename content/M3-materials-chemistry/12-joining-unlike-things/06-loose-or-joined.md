---
title: Loose or joined
---

**Not yet tested by a person.** We planned this lab on paper. All numbers that we expect here are computed, and we say from what.

## The question {#sec:ply-loose}

A paste of flour and water is much softer than paper. Does it matter then whether eight strips are pasted together or only lie on each other? The paper is the same, and the load is the same: the pile carries nothing but its own weight.

Write down two guesses before you start. The end of the loose pile sinks by ______ mm. The end of the joined pile sinks by ______ mm.

::: lab lab:ply-loose-or-joined (Loose or joined?) {kind=home kit=kitchen,models adult=true materials="paper 5 pieces, scissors 1 piece, flour 10 g, water"}

An adult and you. You need about 30 minutes on the first day and 20 minutes on the second. The times are our guess.

::: safety

Read this first, together, to its end.

- **Allergy and asthma:** ask everybody *before* the bag of flour is opened. Nobody with an allergy to wheat, with coeliac disease or with asthma from flour takes part in the way with flour. That group takes a school glue stick instead, one that is made with water and has no solvent. No bag of flour is then in the room. If lips or face swell, or if somebody struggles to breathe, call the emergency number at once [@nhsanaphylaxis2026].
- **Not for food:** raw flour can carry bacteria [@fdaflour2024]. Nobody tastes the flour, the paste or the paper. Nothing of it goes back into the kitchen food. Write "LAB, do not eat" on the plate and on the pile.
- **No dust:** take the flour out with a spoon, slowly and close to the plate. Do not pour it, and do not blow. No flame and no lit stove is in the room.
- **Scissors:** the adult cuts the paper before the lab, with blunt scissors, sitting down. In the lab nobody cuts.
- **Who:** no child under six and no pet is in the room while flour or paste is on the table.
- **Eyes:** safety glasses are not needed, for nothing splashes, breaks or flies.
- **One night only:** the wet pile lies in a high place, and nobody else can reach it. The next day it is measured and then thrown away. Damp paste grows mould when it stands longer.
- **Throw away:** the paste, both piles and the baking paper go into the waste bin, not into the sink, because paste blocks the pipe. Then wash the table, the plate, the spoon and your hands with soap and warm water.
- **If something goes wrong:** call the emergency number or the poison centre. Write the number here before you start: ______

:::

*The adult, before the lab.* Take two sheets of office paper. Cut eight strips from each sheet, all in the same direction. A strip is 3 cm wide and as long as the short side of the sheet, about 21 cm. You have 16 strips now. Lay out a third sheet to work on, two sheets of baking paper, two heavy books, a ruler, a plate and two spoons.

**The first day.**

1. Look at all strips. Draw a pencil line on each one, 6 cm from its end.
2. Count eight strips and lay them away. They stay loose.
3. Put one level tablespoon of wheat flour on the plate, 10 g at most. Add two spoons of cold water. Stir slowly until no lump is left. With the glue stick, leave this step out.
4. Lay a strip on the third sheet. Spread the paste on it with the back of the spoon, as thin as you can.
5. Lay the next strip on it, edge on edge, with the pencil lines above each other. Press it flat with your hand. Go on until the eight strips are one pile. The top gets no paste.
6. Lay the pile between the two sheets of baking paper, and put one book on it. The adult puts both, with the label, on a high shelf. The adult stands on the floor for this, and the book lies flat with no edge over the shelf.
7. Throw away the rest of the paste and the third sheet. Wash the table, the things and your hands.

**The next day.**

8. Take the joined pile out. Is it dry and stiff at its edges? If it is still wet, leave the baking paper off for an hour.
9. Lay the loose pile on the table and push it over the edge as far as the pencil line. Then 15 cm are free. Put the book on the other end.
10. Hold the ruler upright beside the free end. How many millimetres does the end lie below the top of the table? Write it down.
11. Turn the pile over and measure once more. Paper is often a little curved, and the mean of the two takes this out.
12. Do the same with the joined pile.

| Pile | One side up / mm | Other side up / mm | Mean / mm |
| --- | --- | --- | --- |
| eight loose strips | | | |
| eight joined strips | | | |

**No flour, no glue stick, or no adult with time?** Then do it on paper. Take the two computed values below, and answer the questions with them. Write into your report that they are computed.

:::

::: figure fig:ply-lab-piles {fig=m3-12-lab-loose-or-joined width=1}
The measurement from the side. Both piles have the same paper. The loose one is drawn with the sinking that we computed, the joined one, too.
:::

## What we expect {#sec:ply-loose-read}

Cover this part until your table is full.

*The loose pile* bends like one strip. Each strip carries its own weight and slides a little on the next one. So eight sink as deep as one. For paper of 80 g/m², 0.1 mm thick, we chose a modulus of 3 GPa. The end then sinks by 107 mm. With 2 GPa it is 119 mm, and with 4 GPa 96 mm.

*The joined pile* is a plate, eight times as thick. You know what thickness does: the stiffness of a strip that is bent grows with its third power (@eq:idx-plate). Eight times as thick is 512 times as stiff. Eight loose strips are together only eight times as stiff as one. The rest is a factor of $512/8 = 64$. In general, $n$ joined strips are
$$ \frac{(nt)^3}{n\,t^3} = n^2 $$ {#eq:ply-joined}
times as stiff as $n$ loose ones, when nothing slides.

The end of an ideal joined pile sinks by 3 mm. This is 35 times less than 107 mm. Why not 64 times? The loose pile hangs down so far that its own weight pulls more and more along it and less across it. The law with the factor 64 holds for small bends.

*Your pile is not ideal.* The paste adds some mass and some thickness, damp paper is softer than dry paper, and wet paper gets waves. We expect that anything below 2 cm is a good result for the joined pile. We do not know what you will find, because no person has told us a number yet.

## Why a soft paste is enough {#sec:ply-loose-why}

Take a thin book in both hands and bend it. The pages slide, and at the edge you see a slope. A pile of strips does the same. *The paste has one job: it must stop this sliding.* How large is the stress for that? For our pile it is 0.0018 MPa at most, where the pile leaves the table. That is less than a fiftieth of the pressure of the air. A soft film can do it.

And does the soft film not give way itself? A little. If the seven films are 0.02 mm thick, and as soft as rubber with 1 MPa against shear, they add two hundredths of a millimetre to the 3 mm. We chose both numbers. Even a film ten times softer would add only 0.2 mm.

So the face makes the partners *one body*. The stiffness comes from the paper, and the paste lets the paper use it. You saw the same with threads: the resin bears 3 percent of the load, and it brings the other 97 percent to the threads.

1. Divide your loose value by your joined one. Is the factor nearer to 1, to 8 or to 35? Compare it with your choice on the first page of the chapter.
2. Is the difference between the two sides of one pile larger or smaller than the difference between the piles? What does this say about your ruler and your paper?
3. Finish the sentence: "The paste is softer than the paper, but the pile gets stiffer because ______."

## It did not work? {#sec:ply-loose-trouble}

These are the causes that we expect. No reader has sent a result yet.

- **The joined pile sinks nearly as much as the loose one.** Some faces are open. Bend the pile a little and look at its edge. Do the strips slide? The paste was missing there, or it was still wet.
- **The joined pile is curved.** It dried on one side first. Measure both sides and take the mean.
- **The pile sticks to the baking paper.** Some paste came out at the edge. Take less next time, and wipe the edge.
- **The loose pile touches something below.** Use a table that is higher, or 12 cm of free length for both piles.

## Change one thing {#sec:ply-loose-change}

- Make a pile of *four* joined strips. By @eq:ply-joined it is 16 times as stiff as four loose ones. We computed 12 mm for its end. Say your guess first.
- Put paste only on the 5 cm at the free end. Do the strips still slide? What do you expect, and why?
- Turn the question round. Where would you *not* join the layers, because the thing has to bend easily? Look at a book, a rope and a picture of a leaf spring.

*What the lab shows, and what it does not.* It shows that the way of joining can count for more than the partners do. It says nothing about strength, because nobody pulls a pile apart. And it is a small model: a ski and a wing are built on the same factor, but nobody builds one with flour.
