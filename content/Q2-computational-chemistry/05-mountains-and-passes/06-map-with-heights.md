---
title: A map without lines
---

**An activity on paper.** It takes about 45 minutes. No person has tried it for us yet.

## The question

You get a land as a program gets it: as numbers, with nothing drawn. Can you find its valleys and its passes, and can you say which way from one valley to another is the lowest?

::: lab lab:sad-map-with-heights (One hundred heights) {kind=activity materials=none}

You need a pencil, an eraser, two colours and a ruler. Nothing in this activity can hurt you.

**Before you start.** Look at the sheet of @fig:sad-lab-sheet for ten seconds, no longer. How many valleys has the land, and how many passes? Write down both numbers.

**The lines.**

1. Draw the line for the height 40. It goes between two neighbours if one is lower than 40 and the other one is higher. Between 33 and 57 it passes closer to the 33. Go on until the line closes.
2. Do the same for 20, 30, 50, 60, 70 and 80. Lines of different heights never cross.

**The places.**

3. Mark each valley with a small circle. All eight neighbours are higher there.
4. Mark each pass with a cross. Look for places where two bays of low ground nearly touch. Along one direction the numbers fall to both sides, and along the other one they rise to both sides.
5. Mark the peak with a triangle.

**The way down.**

6. Lay the ruler on a pass. Draw an arrow of the length of half a field in the direction in which the ground falls. At its tip, turn the ruler until it is at a right angle to the lines there, and draw the next arrow. Go on until you are in a valley.
7. Do the same to the other side of the pass, and then for the other passes.

**The question for the walker.** She stands in the upper left valley and wants to go to the lower one. She hates to climb. Which way do you tell her, and what is the highest place on it?

:::

::: figure fig:sad-lab-sheet {fig=q2-05-lab-map-with-heights width=1}
The sheet of the lab: one hundred heights in metres, for an invented land. Enlarge it on a screen or on a copy, so that there is room for your lines.
:::

## Compare

Do your own work first. These are our lines, drawn by a program from the same land.

::: figure fig:sad-lab-solved {fig=q2-05-lab-map-solved width=1}
The land of the sheet with its lines, a line for each 10 m. Circles are valleys, crosses are passes, and the triangle is the peak. The thick lines are the ways down from the three passes.
:::

| Place | Where on the sheet | Height |
| --- | --- | ---: |
| upper left valley | C3 | 11 m |
| upper right valley | between G4 and H4, near H4 | 16 m |
| lower valley | F8 | 20 m |
| pass between the two upper valleys | between E3 and F3 | 50 m |
| pass between the right and the lower valley | G6 | 46 m |
| pass between the left and the lower valley | D6 | 68 m |
| peak | E5 | 76 m |

*Your numbers are a little different.* You see the land only at one hundred places, and a pass seldom lies on one of them. If you were off by half a field and by three metres, you did well.

*Three valleys, three passes, one peak.* Did you find three passes? Many eyes stop at two, for the third one lies high and its bays are narrow. There is a rule that can help you. On a land that is high all round its edge, the valleys minus the passes plus the peaks always make 1. Here $3 - 3 + 1 = 1$. So a map with three valleys, two passes and one peak cannot be right: something is missing. You prove a rule of this kind in @exr:sad-island.

*The way for the walker.* The straight way goes over the pass at D6, and there she has to climb to 68 m. The way round, through the upper right valley, has two passes, but the higher one is only at 50 m. If she hates to climb, she goes round. It is longer, and the highest place is 18 m lower. Chemists meet this all the time. A reaction in two steps over two low passes often wins against a single step over a high one.

*And who told you where a pass leads?* You did, with the ruler. Before the walk down, the pass at G6 was only a cross.
