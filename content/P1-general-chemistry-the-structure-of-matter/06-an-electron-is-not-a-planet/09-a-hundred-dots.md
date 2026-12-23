---
title: A hundred dots
---

**Not yet tested by a person.** We planned this lab on paper and with a small program. Nobody has dropped the pen for the book yet, so each reading that we print here is simulated.

## The question {#sec:orb-lab-dots-question}

@sec:orb-dots-in-a-shell left you with two sentences that sound like a quarrel. The densest place is the nucleus, and the most common distance is 53 pm. You saw both in the graphs of this book. Can you make both yourself, from one sheet of paper with a hundred dots?

Write your prediction before you start. I aim at one point a hundred times. The ring with the most dots will be ring number ______, because ______.

::: lab lab:orb-darts (Aim at one point a hundred times) {kind=home kit=kitchen,pharmacy materials="safety-glasses 2 pieces"}

You need a washable felt pen with a soft tip, two sheets of paper, a pair of compasses, a ruler, ten sheets of newspaper, a table and safety glasses. An old pen is best, since the tip gets blunt. If somebody sits at the table with you, that person needs glasses too. The lab takes about 40 minutes.

::: safety {}

- **Wear safety glasses.** A pen that lands on its tip can jump up, and a drop of ink can fly. Lean back, so that your face is never over the sheet.
- **Only a felt pen with a soft tip falls here.** A pencil, a ball pen, a pair of compasses or a dart has a hard point, which can go into a hand or a foot. So close the compasses and put them away before each round of drops.
- **Let the pen go, and do not throw it.** The tip starts 20 cm above the sheet and no higher, because a pen that falls farther jumps farther. Your other hand lies in your lap. If the pen rolls off the table, let it fall and pick it up afterwards.
- **The cap of the pen can stick in the throat of a small child.** So do the lab where no child under six years is in the room, and keep the cap in your pocket. At the end put the cap on the pen, and put the pen where a small child cannot reach it.
- **Ink:** the newspaper protects the table. Do not eat or drink here, and wash your hands at the end.
- **Throw away:** the newspaper goes to the waste paper, and a dried pen goes into the waste bin. Nothing goes into the sink. The sheet with the dots is yours to keep.
- **If the pen or a drop of ink hits an eye,** do not rub. Rinse ink out with clean water, and get medical help. **If somebody has a cap in the throat, call the emergency number of your country at once.** Write it here before you start: ______

:::

**Make the sheet.**

1. Mark a point in the middle of one sheet. Draw ten circles around it, with the radii 1 cm, 2 cm and so on to 10 cm. The round piece in the middle is ring 1. The strip from 1 cm to 2 cm is ring 2.
2. Put the compasses away. Lay the newspaper on the table and the sheet on it. The soft pile takes the jump out of the pen.

**Drop the pen.**

3. Hold the pen at its upper end between two fingers, with the tip down and 20 cm above the middle of the sheet, as in @fig:orb-lab-darts-setup. Check the height with the ruler, then put the ruler aside. Aim at the point, lean back and let go.
4. A pen that falls over draws a tail. Only the thick end of the mark counts, where the tip came down.
5. Lay the other sheet, with a point in its middle, on the newspaper and try ten drops there first. If seven or more of them lie within 2 cm of the point, you aim too well for these rings. Then draw your rings 0.5 cm wide. Put the compasses away again before the next drop.
6. Now lay the sheet with the rings on the newspaper again and drop the pen on it a hundred times. Aim at the point each time, also when the last drop went wrong. Each drop counts, and one that misses the rings goes into the row "outside".

::: figure fig:orb-lab-darts-setup {fig=p1-06-lab-darts-setup width=1}
The table from the side, and one mark enlarged. The drawing is not to scale.
:::

**Count.**

7. Count the dots of each ring and write them into the table. Put a small tick at each dot that you have counted. A dot on a line belongs to the ring in which its larger part lies. The sum must be 100.
8. Divide each number by the area of its ring. For rings of 0.5 cm each area is a quarter of the one in the table.

| Ring | Area, cm² | Dots, simulated | Dots for each cm², simulated | Your dots | Your dots for each cm² |
| ---: | ---: | ---: | ---: | --- | --- |
| 1 | 3.1 | 10 | 3.2 | | |
| 2 | 9.4 | 21 | 2.2 | | |
| 3 | 15.7 | 23 | 1.5 | | |
| 4 | 22.0 | 18 | 0.82 | | |
| 5 | 28.3 | 16 | 0.57 | | |
| 6 | 34.6 | 9 | 0.26 | | |
| 7 | 40.8 | 2 | 0.05 | | |
| 8 | 47.1 | 1 | 0.02 | | |
| 9 | 53.4 | 0 | 0 | | |
| 10 | 59.7 | 0 | 0 | | |
| outside | | 0 | | | |

:::

## The analysis {#sec:orb-lab-dots-analysis}

Draw two graphs side by side: the dots of each ring, and the dots for each square centimetre. Then compare them with ours. @fig:orb-lab-darts-paper is the simulated sheet, and @fig:orb-darts-turn has its two graphs. The program let each drop miss by about 2.5 cm to the left or the right, and by about as much toward you or away from you. This is a guess. Your hand may be better.

::: figure fig:orb-lab-darts-paper {fig=p1-06-lab-darts-paper width=0.63}
The sheet after 100 drops. **Simulated.** The rings are 1 cm wide.
:::

Look at the sheet first, without any numbers. Where are the dots closest together? In the middle, at the point where the program aimed. Now look at the counts. Ring 3 has the most dots, 23, and the middle has only 10. Suppose somebody asks how far from the point the pen usually lands. The honest answer is 2 to 3 cm, although no place on the sheet is hit as often as the middle.

::: figure fig:orb-darts-turn {fig=p1-06-darts-turn width=1 interactive=darts-turn}
The same 100 dots in two graphs. **Simulated.** On the left each ring is counted as a whole. On the right the count is divided by the area of the ring.
:::

The areas solve the puzzle. Ring $k$ is a full circle of the radius $k$ without the smaller circle inside it, so its area is $\pi k^2 - \pi (k-1)^2 = \pi(2k-1)$ in square centimetres. The rings have 1, 3, 5, 7 times the area of the first, and so on. Ring 3 has five times the room of ring 1. The dots there are less than half as close, and it still collects more than twice as many.

::: example ex:orb-lab-two-rings (Ring 1 against ring 3)
Ring 1 has 10 dots on $\pi \times 1 = 3.14$ cm², and ring 3 has 23 dots on $\pi \times 5 = 15.7$ cm²:
$$ \frac{10}{\qty{3.14}{}} = \qty{3.18}{}, \qquad \frac{23}{\qty{15.7}{}} = \qty{1.46}{}. $$
So the density of ring 3 is $1.46/3.18 = 0.46$ times that of ring 1. Five times the room and 0.46 times the density give $5 \times 0.46 = 2.3$ times as many dots, and 23 is 2.3 times 10.
:::

**How sure is it?** In the middle not so sure. The first density stands on ten dots, and another run may well give 6 or 9. We let the program do the whole lab 20,000 times. In four of ten runs ring 1 was *not* the densest, only because of chance. Do not repair your numbers when this happens to you. Put the rings together in pairs, 1 with 2 and 3 with 4, so that the first pair has about 30 dots. Then the middle was the densest in 99 of 100 runs. On the website you can make the rings of @fig:orb-darts-turn wider and narrower. Narrow rings show more detail and more accident. Rings that are too wide hide the hill on the left.

You have reached the goal when you have both graphs and can say, in one sentence for each, which question it answers.

## What you see, what is inside, what the symbols say {#sec:orb-lab-dots-three}

**You see:** a hundred dots, close together in the middle and rare farther out. After the hundredth you can foretell the next one no better than the first.

**In the atom:** one dot stands for one measurement on one atom, and a hundred dots for a hundred atoms in the same state. Around a nucleus the electron can be on every side. So there are shells in place of rings, and their room grows faster. Four shells of the same width have 1, 7, 19 and 37 times the room of the innermost one, where four rings have 1, 3, 5 and 7.

**The symbols:** the number of dots in a ring is the density times the area, $N_k = D_k A_k$. For hydrogen the density is $\psi^2$, and the number of dots in the shells is the radial distribution. The Bohr radius is for the electron what the 2 or 3 cm are for the pen.

The pen is a poor electron in one point. It has a path. You saw it fall, and with a film you could follow it from your fingers to the dot. For an electron in an atom nobody has found a path behind the dots. So the sheet shows how to *count* a cloud, and it does not show why there is one.

## It did not work?

No reader has sent a result yet. These are the causes that we expect.

- **Nearly all dots lie in rings 1 and 2.** You aim well. Draw rings of 0.5 cm.
- **The crowd lies beside the point.** Perhaps your hand always lets the pen go a little to one side. Find the middle of the crowd by eye, draw new rings around it, and say so in your notes. Put the compasses away again before you drop anything more.
- **The marks are lines, and no end is thicker.** The pen came down on its side. Hold it at the last centimetre of the shaft, and wait until it hangs straight before you let go. The height stays 20 cm.

## Change one thing

- Drop from 10 cm. Where does the highest column of the left graph go, and what happens to the first column of the right one?
- Mark two points 8 cm apart and aim at them in turn, fifty times each. Is there a dip in the density between them?
- Give somebody only your column of counts, without the sheet and without the areas. Can that person say where the dots are closest together? What is missing?
