---
title: Exercises
---

Thin paper, a ruler and the key of @fig:wlp-key are all that you need. Where a problem speaks of a pattern, it goes on without an end. Colours count only if the problem says so.

## First steps

::: exercise exr:wlp-find-steps {level=1 kind=context views=true}
An egg carton for many eggs has peaks and cups. From above the peaks lie in a net of squares, 5.0 cm from one to the next. The cups lie in the middles of the squares.

(a) Draw the carton from above, with a filled dot for each peak and a ring for each cup. Draw two shortest steps.

(b) How far is it from a peak to the nearest cup? Is this arrow a step?

(c) Draw the carton from the side, cut along a line through peaks and cups. How long is the step along this line?

(d) Name the plane group of your drawing in (a).
:::

::: exercise exr:wlp-seven {level=1 kind=computation}
Somebody has painted a floor and says that it has a lattice and a turn of order 7.

(a) Compute $2\cos(360°/7)$. What does it say?

(b) Take a shortest step of the length 1 and its seven turned copies. Which angles are there between two of them? Which two have the shortest sum, and how long is it?

(c) Now take the *difference* of two neighbours. How long is it? For which orders is this difference shorter than 1?
:::

::: exercise exr:wlp-octagons {level=1 kind=context}
Many old kitchens have a floor of regular octagons with small squares between them, as in @fig:wlp-check-eight. All sides have the same length, 10 cm.

(a) What is the largest turn of this floor? Name its plane group.

(b) How long is the shortest step?

(c) Which part of the floor is covered by the small squares?

(d) "The floor has octagons, so it has a turn by 45°." What is right in this, and what is wrong?
:::

## With more thought

::: exercise exr:wlp-six-patterns {level=2 kind=data views=true}
The iron plates in the street have patterns so that shoes do not slip. @fig:wlp-plates shows six of them.

(a) Find the largest turn of each.

(b) Name the plane group of each with the key.

(c) The bars of plate B stand 3 mm above the iron. Draw a piece with four bars from above, and below it what you see from the front.

(d) Somebody has laid a plate upside down, turned by 180°. On which of the six can you see it?
:::

::: figure fig:wlp-plates {fig=f7-13-problem-manhole-covers width=1}
Six patterns of iron plates.
:::

::: exercise exr:wlp-two-colours {level=2 kind=context}
A mason builds the wall of @ex:wlp-brick-wall with red bricks in each odd row and white bricks in each even row.

(a) Name the plane group if you leave out the colours.

(b) Name it with the colours. Which moves are lost?

(c) How does the shortest upward step change?

(d) A second mason sets red and white bricks in turn within each row, and moves each row by half a brick as before. Is the wall mirrored by an upright line through the middle of a brick, colours included?
:::

::: exercise exr:wlp-matrix-six {level=2 kind=computation}
Take a hexagonal lattice with steps $\mathbf a$ and $\mathbf b$ of equal length and 60° between them. (In @ex:wlp-whole-numbers-only the angle was 120°.)

(a) Where does the turn by 60° bring $\mathbf a$ and $\mathbf b$? Write the matrix in these steps.

(b) What is the sum of its diagonal? Compare with $2\cos 60°$.

(c) Multiply the matrix by itself, and then once more. Which move is the result? Could you have known it?

(d) The matrix with the columns $(0, 1)$ and $(-1, 0)$ also has whole numbers. Which turn is it, and in which lattice?
:::

::: exercise exr:wlp-bricks-thousand {level=2 kind=estimation}
You want to know the step of a brick wall to one part in a thousand. The step is about 25 cm. You have a long tape measure.

(a) With what error can you find the place of one joint? Think of the mortar, and guess.

(b) You measure over $N$ steps and divide. How large must $N$ be? How long is this piece of wall?

(c) Why does the same trick work so well for a crystal in X-rays, and badly for a crystal of only ten cells?
:::

::: exercise exr:wlp-count-long-short {level=2 kind=computation}
Go on with the row of @ex:wlp-row-of-long-and-short.

(a) How many pieces have the lines 8, 9 and 10? How many of them are L, and how many S?

(b) From which line on is the ratio of L to S right to one part in a thousand?

(c) Let L be 1.618 cm and S be 1 cm long. How long is line 10?

(d) Somebody writes LSLLSLSLSLLS. Can this stand in the row? Turn the rule round: put each LS together to one L, and make each single L an S. Then look again.
:::

::: exercise exr:wlp-one-direction {level=2 kind=derivation}
A crystal can have a plus end and a minus end only if an arrow stays as it is under all moves of its class.

(a) How must an arrow lie so that a turn keeps it? And a mirror? What does the inversion do?

(b) Show that no class with two different axes allows an arrow.

(c) Go through the table of families in @sec:wlp-classes, and write down the classes that are left. Count them.

(d) Compare with @fig:wlp-classes. Each class with an arrow also gives a voltage when it is pressed. Is the reverse true? Give an example.
:::

::: exercise exr:wlp-palace {level=2 kind=data}
How many of the 17 plane groups are in the old palace Alhambra in Granada? Four papers have four answers, as Bodner tells it [@bodner2013]. Müller (1944) found 11. Grünbaum and others (1986) found at most 13, and p2, pg, pgg and p3m1 were missing. Pérez-Gómez and Montesinos (1987) said that they had found these missing ones too. Bodner (2013), who left out the colours, found 14, and not p2, pmg and p3m1.

(a) Which plane groups are in the list of Bodner and not in the list of Grünbaum? The names pgg and pmg are the short ones.

(b) What must two people agree on before they count? Name at least two things.

(c) One of the papers may simply have looked at more walls. Which of the differences can come from this, and which cannot?

(d) Write the rule by which *you* would count, so that a third person gets your number.
:::

::: exercise exr:wlp-ice-corners {level=2 kind=data}
Take the numbers of ice from @ex:wlp-ice: $a$ = 4.506 Å, $c$ = 7.346 Å, group $P6_3/mmc$ [@goto1990].

(a) How far does the $6_3$ axis climb? What is this axis done twice, and three times?

(b) The flake turns by 0°, 60°, 120°, 180°, 240° and 300° onto itself. Which of these turns are moves of the crystal without a push?

(c) A flake is 0.10 mm thick along $\mathbf c$. How many cells is this? By which part of its thickness must you push it for the turn by 60°?

(d) So why do all six arms look alike?
:::

::: exercise exr:wlp-say-what-not {level=2 kind=context}
Ice and the metal magnesium have the same space group, $P6_3/mmc$.

(a) Name three things that the two have in common because of this.

(b) Name three things in which they differ, although the group is the same.

(c) A student writes: "Ice floats because of its symmetry." What do you answer?
:::

## Hard nuts

::: exercise exr:wlp-two-glides {level=3 kind=derivation}
A pattern has a glide along $x$ and a glide along $y$. The lines cross at the origin. The steps are 1 along both axes. So the first glide sends $(x, y)$ to $(x + \tfrac12, -y)$, and the second one sends it to $(-x, y + \tfrac12)$.

(a) Do the first and then the second. Which move is this?

(b) Where is its centre? Does the centre lie on one of the two lines?

(c) Do them in the other order. What changes?

(d) Which name does the key give to a pattern that has these moves and no others?

(e) Replace the second glide by the mirror $(x, y) \to (-x, y)$. Where is the centre now, and what is the name?
:::

::: exercise exr:wlp-lattice-half-turn {level=3 kind=derivation}
(a) Show that each plane lattice has a half turn about each of its points.

(b) Show that it also has a half turn about the middle between any two of its points. How many different kinds of such centres are there, if two centres count as one kind when a step joins them?

(c) Show that a lattice in space always has inversion centres. Which of the 32 classes can then be the class of a *lattice*, with nothing on its points?

(d) A crystal of class $\mathrm{C}_1$ has no centre. Is this against (c)?
:::

::: exercise exr:wlp-friezes {level=3 kind=derivation views=true}
A border on a wall or on a plate repeats in *one* direction only. Such a pattern is called a frieze.

(a) Which turns can a frieze have? Which mirrors? Which glides?

(b) Show that there are exactly seven kinds. Leave out the pushes first, and see which groups can remain. Then ask for each of them if the level mirror comes with a push.

(c) Write each kind with capital letters. For example, FFFF has only the step. For two of the seven you need more than one kind of letter, or a letter and its upside-down copy.

(d) Draw one of the seven on a strip of paper, and bend the strip to a ring like a crown. Draw the crown from above and from the side. Which move of the ring does the step become?
:::
