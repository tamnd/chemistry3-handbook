---
title: The third layer
---

One layer of balls is packed when each ball has six neighbours. How do you lay the second layer on it, and the third?

## Two kinds of hollows {#sec:ccp-hollows}

Look down on one packed layer. Call the places of its balls A. Between each three balls there is a hollow. Count them: there are twice as many hollows as balls. Now try to lay a second layer. A ball rolls into a hollow by itself. But two neighbouring hollows are too close together, and two balls do not fit side by side (@fig:ccp-places-b-and-c). So a second layer can use only *every other* hollow.

::: figure fig:ccp-places-b-and-c {fig=m2-03-places-b-and-c width=1}
A packed layer A from above and its two kinds of hollows. A layer can fill all hollows B or all hollows C. A ball in a B and another in the C beside it would overlap.
:::

This makes two families. Name them B and C. A second layer lies on B or on C. Does it matter which one? Not yet. Walk around the table by a sixth of a round, and the hollows that you called B are now those that your neighbour calls C. Two layers are two layers.

Three places in the plane, A, B and C: each is a packed layer, and each is the other one, pushed by a short step. This is all you need for the rest of the chapter.

## The choice {#sec:ccp-third-layer}

Now the third layer. The second one lies on B. It has hollows too, of two kinds. Where are they, seen from above? One kind lies over the balls of the first layer, over A. The other kind lies over the hollows of the first layer that stayed free, over C.

Most people see only one place here, because they look at the top layer and it looks the same everywhere. It is the same for the ball that you lay. It is not the same for the *first* layer (@fig:ccp-third-layer-has-a-choice).

::: figure fig:ccp-third-layer-has-a-choice {fig=m2-03-third-layer-has-a-choice width=1 interactive=third-layer-has-a-choice}
The third layer has a choice. Left: it lies over the first one, and the stack reads A B A. Right: it lies over the free hollows, and the stack reads A B C.
:::

Go on in both ways:

- **Two letters.** The third layer repeats the first, A B A B and so on. After two layers all is as before. This stack is called *hexagonal close packing*, hcp for short.
- **Three letters.** The fourth layer repeats the first, A B C A B C and so on. This stack is called *cubic close packing*, ccp for short. Why "cubic"? No cube is in sight. @sec:ccp-cube-in-stack finds it.

And nothing forces you to be regular. A B A C, A B C B, or a row that a coin has thrown: each of them works. There is one rule only, *no layer lies on one with the same letter*. Two equal letters side by side would put ball over ball, as in the simple cube.

::: definition def:ccp-close-packing (Close packing) {lean="none: a definition of a word"}
A **close packing** is a stack of packed layers of equal balls in which each layer lies in the hollows of the layer below. [[close-packing]]
:::

::: definition def:ccp-stacking (Stacking sequence) {lean="none: a definition of a word"}
The **stacking sequence** of a close packing is the row of letters A, B, C that names the place of each layer, from the bottom to the top. Neighbours in the row are never equal. [[stacking-sequence]]
:::

::: figure fig:ccp-letters-of-a-stack {fig=m2-03-letters-of-a-stack width=1}
Three stacks from the side, along a row of balls. The letters climb with the layers. A B leans to one side and back again, A B C goes on leaning, and A B A C does both in turn.
:::

The view from the side is the one that you should learn to draw (@fig:ccp-letters-of-a-stack). Look along a row of balls. The three places become three columns. A stack of the type A B is a zigzag. In A B C the balls march to the right for ever.

## All of them are equally dense {#sec:ccp-equally-dense}

Is one of these stacks fuller than another?

Think of the floor. In a packed layer each ball owns the same area, the rhombus of @fig:ccp-square-and-hexagon. Think of the height. A ball in a hollow stands on three balls. The four of them are a tetrahedron with the edge $d$, and its height is
$$ h = \sqrt{\tfrac23}\;d = 0.816\,d . $$ {#eq:ccp-layer-height}
It does not ask whether the hollow was a B or a C. So each layer adds the same height with the same number of balls, and the stack fills the same share whatever its letters are.

Why is the height $\sqrt{2/3}\,d$? The top of the tetrahedron stands over the middle of the triangle below, and the middle lies $d/\sqrt3$ from each corner. So $h^2 = d^2 - d^2/3 = \frac23 d^2$.

This gives the share without any cube. One ball owns the area $\frac{\sqrt3}{2}d^2$ and the height $h$, so it owns the volume $d^3/\sqrt2$. Its own volume is $\frac{\pi}{6}d^3$. Divide, and you have $\pi\sqrt2/6 = 0.740$. The next section finds the same number on another way.

::: remark rem:ccp-as-many-as-you-like (More than two best piles)
So there is not one best pile. There are as many as there are rows of letters, and that is without end. When a book says "the two close packings", it means the two that repeat after two and three layers. They are the shortest ones and the most common ones, and no more.
:::

## Twelve neighbours, in two ways {#sec:ccp-twelve}

If the stacks are equally dense, can a ball tell in which one it sits?

Count its neighbours. Six lie in its own layer, three below and three above. That makes twelve in each stack. Now look from above at the three below and the three above. In A **B** A the layers on both sides of B have the same letter. The upper triangle lies exactly over the lower one. In A **B** C the letters differ, and the upper triangle is turned by 60° (@fig:ccp-twelve-neighbours-twice).

::: figure fig:ccp-twelve-neighbours-twice {fig=m2-03-twelve-neighbours-twice width=1}
The twelve balls around one, in both stacks. Below each one the same view from above: the triangle over the ball and the triangle under it. Left they lie over each other, right they are turned against each other.
:::

So a ball can tell. The number of neighbours is the same, and their distance is the same. Only the direction of three of them is different. If the balls were nothing but hard balls, no force would care. Real atoms care a little, and @sec:ccp-almost-equal says how little.

::: figure fig:ccp-check-write-the-letters {fig=m2-03-check-write-the-letters width=1}
Three stacks from the side. The lowest layer is A in each.
:::

::: check chk:the-third-layer
1. Write down the letters of the three stacks in @fig:ccp-check-write-the-letters. Which one is hcp, and which one is ccp?
2. A stack begins with A B. How many ways are there to lay the next *three* layers?
3. Your neighbour says: "In A B A the third layer lies on the first, so it is lower than in A B C." Where is the error?
:::
