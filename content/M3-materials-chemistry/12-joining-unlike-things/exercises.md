---
title: Problems
---

Unless a problem says something else, take 3.0 GPa for every resin. Shares are shares of the volume. All problems are for paper and pencil. Nobody cuts, breaks or grinds a thread of glass or carbon, or a part that has them inside.

## First steps

::: exercise exr:ply-thirty-percent {level=1 kind=computation}
A shell for a small boat has only 30 percent of glass threads, 68.2 GPa each, all in one direction.

1. Compute the modulus along and across the threads.
2. Compare both with the part of @ex:ply-glass, which has 60 percent. Which of the two values suffers more?
3. Which share of the load do the threads carry now, in a pull along them?
:::

::: exercise exr:ply-partners-and-jobs {level=1 kind=context}
Four things: a tyre of a bicycle with cords in the rubber, a wall of bricks and mortar, a wing of a dragonfly with its veins, and a sheet of corrugated cardboard.

1. Who is the matrix, and who is the filler? Write "no good answer" where it fits.
2. Which partner carries a pull, and what is the other one for?
3. What would be missing if the second partner stayed away? One sentence for each.
:::

::: exercise exr:ply-weaker-side {level=1 kind=computation}
The fibre of @ex:ply-critical, 16.8 µm thick with 3,179 MPa, comes without its coat. The face then bears only 15 MPa. We chose this number.

1. How long is the critical length now?
2. A maker chops the threads to 1.0 mm. With the good face they were long enough. What are they now, and what will a broken part look like?
3. Name two ways to save the part without a new coat.
:::

::: exercise exr:ply-threads-in-a-paddle {level=1 kind=estimation}
How many threads does the hand hold? The shaft of a paddle is a tube, 30 mm wide outside, with a wall of 1 mm. We chose these sizes. The threads run along it, are 7 µm thick and have 60 percent of the room.

1. Guess first: a thousand, a hundred thousand or a million?
2. Estimate the number with the area of the wall and of one thread.
3. One thread breaks. What part of the load does the shaft lose at this place? Why is this good news compared with a shaft of one solid?
:::

## Two ideas

::: exercise exr:ply-share-from-density {level=2 kind=computation}
A part of carbon threads in resin has a density of 1.62 g/cm³. The thread has 1.75 [@wikipediatensilestrength2026], and for the resin we chose 1.28.

1. Compute the share of the threads by volume.
2. Compute the share by mass.
3. The part has 2 percent of bubbles that you do not know of. Is the true share of threads larger or smaller than your result? Compute it.
:::

::: exercise exr:ply-ski {level=2 kind=context}
@fig:ply-problem-ski shows a cut through a ski: stiff layers above and below, a light core of wood between them, and an edge of steel. A ski of the year 1950 had aluminium around a core of plywood [@wikipediaski2026].

1. You go through a hollow. The snow carries both ends of the ski, and you stand in the middle. Which layer is stretched, which one is pressed, and which one feels little of both?
2. Somebody wants to leave out the core, because "it carries nothing". What happens to the stiffness?
3. What does the *glue* between layer and core have to do? Think of the loose pile of @lab:ply-loose-or-joined.
4. What is the job of the edge, and why is it not made of wood?
:::

::: figure fig:ply-problem-ski {fig=m3-12-problem-ski width=1}
A cut through a ski, drawn thicker than it is.
:::

::: exercise exr:ply-equal-pull {level=2 kind=derivation}
Derive @eq:ply-across. Two solids lie in a row and are pulled. The whole length is $L$, and the first solid has the part $V_\mathrm{f}L$ of it.

1. Why is the stress the same in both?
2. Write the stretch of each part with its modulus. Add them.
3. Divide by $L\sigma$, and compare with @eq:ply-across.
4. Let $E_\mathrm{f}$ grow without end. What remains? Check it with the factor 2 of @sec:ply-same-stretch.
:::

::: exercise exr:ply-broken-face {level=2 kind=context views=true}
Three parts of glass threads in resin were broken in a laboratory. @fig:ply-problem-face shows each of them from the side, and the same face from above.

1. Look at the ends of the threads. In which part did they slip far, in which one a little, and in which one not at all?
2. Look at the face from above. What do the empty holes belong to?
3. Which part cost the crack most, if all three have threads of the same length? Take the words *critical length* into your answer.
4. In one part there are bubbles beside the threads. What went wrong, and when?
:::

::: figure fig:ply-problem-face {fig=m3-12-problem-broken-face width=1}
Three broken parts: above from the side, below from above. Sketches.
:::

::: exercise exr:ply-three-points {level=2 kind=data}
A group made blocks with many thin walls of a ceramic, the mineral of bones, and filled the room between them with a polymer [@tabrizian2023]. The blocks are meant to replace bone one day.

| Ceramic, share of the volume | Measured modulus / GPa |
| ---: | ---: |
| 0.60 | 10.11 |
| 0.70 | 14.36 |
| 0.80 | 19.75 |

Take 3 GPa for the polymer. For the ceramic take 83 GPa, the value of enamel. We chose both.

1. Compute both limits for each block.
2. Draw them against the share, and put in the three points. Are they nearer to the upper or to the lower line?
3. What does the place say about the way in which the ceramic reaches through the block?
4. Somebody says: "The blocks lie on the upper line, but the ceramic is softer than we think." How stiff would it have to be for each of the three? What speaks against this idea?
:::

::: exercise exr:ply-five-times-thinner {level=2 kind=context}
An advertisement says: "Carbon fibre is five times as strong as steel, so our frame can be five times as thin." A part with carbon threads along the pull breaks at 1,240 MPa and has 181 GPa [@wikipediaspecificstrength2026; @wikipediaspecificmodulus2026]. Steel 1025 yields at 248 MPa and has 200 GPa [@milhdbk1994a].

1. Which part of the sentence is right?
2. The tube becomes five times as thin. What happens to its stiffness in a pull?
3. Which second thing does the sentence hide? Think of the direction.
4. Write a fair advertisement in two sentences.
:::

## An evening each

::: exercise exr:ply-square-of-n {level=3 kind=derivation}
Why is a pile of $n$ joined strips $n^2$ times as stiff in bending as $n$ loose ones? And what does a stack do whose sheets are not alike?

::: figure fig:ply-problem-sheets {fig=m3-12-problem-sliding-sheets width=1}
A pile that is bent, loose on the left and joined on the right. Look at the free ends.
:::

1. The stiffness of a strip with the thickness $t$ is $k\,t^3$, by @eq:idx-plate. Write the stiffness of $n$ loose strips and of one strip with the thickness $nt$. Divide.
2. In a joined pile, a layer that lies between the distances $a$ and $b$ from the middle has the share $(b^3 - a^3)$, times its modulus. Check that $n$ equal layers give the result of step 1.
3. Take a plywood of five equal sheets with $E$, $0.05E$, $E$, $0.05E$, $E$. Compute how stiff it is in bending along the board, compared with a solid board of $E$. Then do it across.
4. The same for three sheets. Which board would you take for a shelf that lies on two supports, and which way would you lay it?
:::

::: exercise exr:ply-index-of-a-pole {level=3 kind=derivation}
In Chapter 5 you chose a solid for a light, stiff pole. Now the *share of threads* is a free size as well.

1. Write the density $\rho(V)$ and the modulus $E(V)$ along the threads, for carbon threads with 257 GPa and 1.75 g/cm³ in a resin with 3.0 GPa and 1.28 g/cm³.
2. Put both into the index $M_2 = \sqrt{E}/\rho$ (@eq:idx-m2). Compute it for $V = 0$, 0.6, 0.7 and 1.
3. From which share on is the pole better than one of aluminium alloy, with $M_2 = 3.05$? Try a few values.
4. The index still grows at $V = 1$. Why does nobody build a pole of threads with no resin at all? Give two reasons from this chapter.
:::

::: exercise exr:ply-warm-held {level=3 kind=computation}
In @ex:ply-warm-pair a strip of plastic sat on a thick rail of steel. Now it is a strip of aluminium. It grows by $23.1\times10^{-6}$ for each kelvin [@wikipediathermalexpansion2026] and has 68 GPa [@wikipediayoungsmodulus2026]. The steel grows by $12\times10^{-6}$. Both get 40 K warmer. @fig:ply-warm shows the pair of the example.

1. Compute the stress in the aluminium, when the glue holds everywhere.
2. The plastic differs from steel twelve times as much as the aluminium does. Compare the two stresses. What surprises you?
3. Now take a coat of concrete, 30 GPa, on the same steel. The two differ by $1\times10^{-6}$ at most. Compute the stress. A concrete tears at 2 to 5 MPa [@wikipediatensilestrength2026]. Is it safe from this side, and what if the difference were as for aluminium?
4. Which *two* properties would you look at first when you join two solids that will get warm?
:::

::: exercise exr:ply-half-angle {level=3 kind=data views=true}
Use @fig:ply-turn and the nine bars in `data/M3/turned-fibre`. The model behind the line is
$$ \frac{1}{E(\theta)} = \frac{\cos^4\theta}{E_1} + \frac{\sin^4\theta}{E_2} + \left(\frac{1}{G} - \frac{2\nu}{E_1}\right)\sin^2\theta\cos^2\theta $$
with $E_1 = 210$, $E_2 = 7.3$ and $G = 5.15$ GPa and $\nu = 0.26$ [@chamis1978].

1. At which angle does the layer have half of its 210 GPa? Read it from the line first, and then compute.
2. Which of the three terms is the largest at 10 degrees? Which partner does it belong to?
3. Lay a pencil on the table as "threads", and turn a ruler as "pull" by this angle. How far beside the pencil's direction does the ruler point after 30 cm?
4. A worker lays the threads by hand and is off by 3 degrees. Compute what this costs. What would you write into the instructions?
:::

::: exercise exr:ply-plates-across {level=3 kind=estimation}
How many plates of mineral lie across the wall of a bone?

1. The wall of the bone is 5 mm thick. We chose this. A plate is 1.5 to 4 nm thick, and the mineral has 40 percent of the room. Estimate how many plates a needle would meet on its way through the wall, if all plates lay flat across it.
2. Between which two values does the number lie when you use the thinnest and the thickest plate?
3. A crack goes the same way. It loses its straight path a little at each plate, say by 5 nm. How much longer does its way get? Does this explain the toughness?
4. What else must happen at the faces? Name two things from @sec:ply-weak-wall.
:::
