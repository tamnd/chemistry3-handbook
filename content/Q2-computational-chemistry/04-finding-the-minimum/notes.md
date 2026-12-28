---
title: Notes
---

## Sources and numbers

The energies, slopes and wavenumbers of molecules come from our own runs with PySCF 2.15.1 [@sun2026]. The walker was the program geomeTRIC 1.1 [@geometricdocs2026]. The folder `walks` of Q2 holds each step of each walk, the program that made them, and the version numbers. What this chapter says about names, circles of trust and marks is from the manual of geomeTRIC. Another program has other numbers there.

The test surface has a paper of 1979 by Müller and Brown behind it. We did not have it. The twenty constants are from a paper that prints them [@pal2024], and we checked its lowest valley and its high pass with our own program. The walks on this surface, the counts of steps and the colours of the map are in the folder `muller-brown`.

The measured lengths of the five molecules of two atoms are from the tables of Huber and Herzberg [@huberherzberg2026]. Those of methane, carbon dioxide, water and ammonia are from a data bank of NIST [@nistgeometry2022]. For carbon dioxide the bank does not say if the length belongs to the lowest point of the curve. The difference would be a few tenths of a picometre.

The output that does not settle, the four lists of @fig:min-check-minimum and the methods paragraph are invented. So are the hiker and her village.

## History

::: note {for=history}
The rule of @alg:min-steepest is old, and the walk that learns is not. The four papers behind the name BFGS are from 1970 [@wikipediabfgs2026]. Broyden, Fletcher, Goldfarb and Shanno came to the same rule, each by another way. That often happens when a time is ripe: computers could now store a table of numbers, but a table of true curvatures still cost too much. The table itself is from the 19th century, and it was named after Ludwig Otto Hesse later [@wikipediahessian2026].
:::

## For teachers

::: note {for=teachers}
Begin with the activity of @lab:min-walk-in-fog, before anybody opens the book. It takes one lesson. Collect the ends of all pairs on the board, and do not say which is right. If two pairs ended in two valleys, the class has found the main idea of @sec:min-valley-of-the-start by itself. No class has tried it yet, so tell us how it went.

Let the students argue about the straight water before they see the answer. We expect that most choose A. The question "In which direction should it bend?" often opens the door.

A walk with a real program fits well here, if a computer is at hand. A water molecule takes seconds. Let each student type another bad start and collect the ends in one table.
:::

## One open question

No walker knows whether the valley of its end is the lowest one. For a surface with two numbers you can colour the whole map. For a molecule of thirty atoms nobody can. Is there a cheap sign, seen from the bottom of a valley, that a lower one exists? None is known that always works. Chapter 7 has the best tools of today, and all of them are ways to start again.

## Where to read on

- Chapter 5 looks for the passes, the places with exactly one curvature below zero.
- Chapter 6 makes heats and entropies from the list of wavenumbers.
- Chapter 7 looks for all valleys of a molecule that can turn.
- F1, Chapter 6, has the bowl and the pass with two variables (@thm:var-bowl-or-pass), and Chapter 9 the main directions (@thm:eig-spectral).
- F5, Chapter 5, has the false valley of a fit (@ex:cur-false-valleys). It is the same trouble on another land.
