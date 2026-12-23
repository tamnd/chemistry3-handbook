---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Numbers without a source are made up. All of this is work on paper.

## First steps

::: exercise exr:cro-syrup {level=1 kind=computation}
A sugar syrup at 25 °C is ten times as thick as water. What is the limit $k_\mathrm{D}$ in it for two neutral partners of one size? How long does a perfect partner A live in the syrup, if there is 0.01 mol/L of B? And in water?
:::

::: exercise exr:cro-life {level=1 kind=computation}
A reacts with B at each first touch, and there is 0.1 mmol/L of B. Compute the mean life of A in water, in ethanol and in glycerol at 25 °C with the table in @sec:cro-liquids. You have a camera that takes a thousand pictures in a second. In which of the three liquids can you see A vanish?
:::

::: exercise exr:cro-one-nanosecond {level=1 kind=estimation}
A small molecule in water has $D = \qty{1e-9}{m^2/s}$. How far does it typically get in a nanosecond, in a microsecond, in a second and in an hour? Guess the last one first. Compare each distance with a thing that you know. Then say why nobody waits for sugar to spread in a cup of tea.
:::

::: exercise exr:cro-which-faster {level=1 kind=computation views=true}
Somebody adds a salt that takes no part. Does the rate constant rise, fall or stay?

- *(a)* $\ce{S2O8^2-}$ with $\ce{I-}$;
- *(b)* $\ce{Co(NH3)5Br^2+}$ with $\ce{OH-}$;
- *(c)* an ester with $\ce{OH-}$;
- *(d)* two ions $\ce{Fe^2+}$ and $\ce{Co(C2O4)3^3-}$.

Now change the view. Find the line of each case in @fig:cro-salt-lines, or say between which two lines it would run. Then change it once more. For one case that rises and one that falls, say in two sentences what the cloud of ions does to the two *particles*.
:::

## Two ideas at once

::: exercise exr:cro-share-of-the-way {level=2 kind=derivation}
Start from @eq:cro-arrives-reacts.

- *(a)* Derive @eq:cro-way-and-act.
- *(b)* Show that at the touching distance the share $c_d/c$ of B is left, with $c_d/c = 1 - k/k_\mathrm{D}$.
- *(c)* You make the liquid one percent thicker. By how many percent does $k$ fall? Show that the answer is $k/k_\mathrm{D}$ of a percent, and say in words what this number means.
:::

::: exercise exr:cro-too-fast {level=2 kind=context}
In a report you read: "The constant of the reaction of the two neutral dyes in water at 25 °C is $3.0 \times 10^{11}$." There is no unit. The table beside it has times in minutes. What do you suspect, and what is the constant then? Name two other ways in which a true constant in water can stand above seven billion. Does one of them help here?
:::

::: exercise exr:cro-two-and-two {level=2 kind=computation}
A 2+ ion and a 2− ion meet in water at 25 °C. Compute the factor $f$ at a distance of 0.75 nm and at 0.40 nm. Then compute the product $d \cdot f$ for both. What do you notice? What is the factor at 0.75 nm if both ions have the charge 2+? Give a reason why the pull gains so little and the push loses so much.
:::

::: exercise exr:cro-three-points {level=2 kind=data}
A step between two ions was run in water at 25 °C with three amounts of a salt (invented points).

| $I$, mol/L | 0.001 | 0.010 | 0.040 |
| --- | --- | --- | --- |
| $k$, L/(mol s) | $3.2 \times 10^{4}$ | $2.1 \times 10^{4}$ | $1.25 \times 10^{4}$ |

Find the product of the charges from a graph like @fig:cro-salt-lines, and the constant $k_0$ without salt. Which charges can the two ions have? Can the graph tell which of the two is the plus ion? What would you trust less: the product from the first two points, or from the last two?
:::

::: exercise exr:cro-enzymes {level=2 kind=data}
How often does an enzyme catch its partner when both are thin? Biochemists give a constant for it, in L/(mol s). A collection has these [@wikipediamichaelismenten2026; @wikipediadiffusionlimitedenzyme2026].

| Enzyme | Constant, L/(mol s) |
| ------------------------ | --------- |
| chymotrypsin | 9.3 |
| ribonuclease | $1.0 \times 10^{5}$ |
| fumarase | $1.6 \times 10^{8}$ |
| carbonic anhydrase, with $\ce{H2CO3}$ | $1.5 \times 10^{10}$ |

- *(a)* How far below seven billion is each of the first three?
- *(b)* An enzyme is large, and its partner is small. For two balls whose radii have the ratio $q$, the limit is $(1 + q)^2/(4q)$ times $8RT/(3\eta)$. Compute it for $q$ = 7.5. Is the last line of the table possible?
- *(c)* An enzyme reacts only at one small place and not on its whole surface. Does this make the limit higher or lower? Which of the four would you now test in thicker water?
:::

::: exercise exr:cro-charge-spreads {level=2 kind=context views=true}
A chloride ion takes the place of the iodide in iodomethane. A friend finds that the step is 500 times faster in a new solvent than in methanol.

- *(a)* As a sketch: draw both hills into one picture, and put the pass of both at the same height. Where is the start of each?
- *(b)* As a number: how many kJ/mol are between the two starts, if the solvent changes nothing at the pass?
- *(c)* As particles: which molecules stand round the chloride ion in methanol, and what do they do with their $\ce{O-H}$ ends? What is missing in the new solvent?
- *(d)* Guess: does the new solvent have $\ce{O-H}$ groups?
:::

::: exercise exr:cro-glue {level=2 kind=context}
A glue of two parts gets thick while it hardens. Say that the act has a constant of 10 L/(mol s) and that the glue starts with 10 Pa s, as thick as honey. With each tenth of the glue that has hardened, it gets ten times as thick (@fig:cro-problem-glue, an invented glue). At which share does the way take over from the act? What is left of the rate constant at 70 percent? Why does such a glue never get ready in the cold, and why do some makers warm it at the end? Name one reason why @eq:cro-limit is a poor law for this case.
:::

::: figure fig:cro-problem-glue {fig=p4-12-problem-glue-that-thickens width=0.95}
For @exr:cro-glue. The rate constant of an invented glue, as a share of its first value, against the share that has hardened.
:::

## Three stars

::: exercise exr:cro-flat-stream {level=3 kind=derivation}
In a membrane or on a surface partners walk in two directions and not in three.

- *(a)* First the ball once more. Let the concentration at the ball be $c_d$ and not zero. Follow the lines of @der:cro-smoluchowski and show that the stream is $4\pi Dd\,(c - c_d)$. This is the left side of @eq:cro-arrives-reacts.
- *(b)* Now the flat world. A disc with the radius $d$ takes each B that touches it. At a distance $R$ the concentration is held at $c$, in particles for each square metre. Find the curve $c(r)$ and the stream.
- *(c)* Let $R$ go to infinity in both worlds. What happens to the stream? What does this say about a crowd on a surface, and about the two walkers of @lab:cro-two-walkers?
:::

::: exercise exr:cro-chance-to-escape {level=3 kind=derivation}
Derive @eq:cro-escape, the curve of @fig:cro-escape. Let $p(r)$ be the chance that a partner at the distance $r$ parts for ever.

- *(a)* The partner makes one small step in a random direction. Say why $p$ at its place must be the *mean* of $p$ over all the places where it can land.
- *(b)* A concentration that has come to rest has the same property. So $p$ obeys the same equation as $c$. Which values does $p$ have at the ball and far away?
- *(c)* Write down $p(r)$. Test it: 0.4 nm for the touch, 1.2 nm for the start.
- *(d)* From which distance do 90 of 100 pairs escape?
:::

::: exercise exr:cro-pair-in-hexane {level=3 kind=estimation}
A fast ray tears an electron out of a molecule in hexane. The electron comes to rest 5 nm from the plus ion that it left. How many of such pairs escape? For two opposite single charges, and if the touching distance is small against $r_\mathrm{c}$, the chance is $p = \mathrm{e}^{-r_\mathrm{c}/r_0}$. Use this first as given, for hexane and for water. Then derive it: which quantity is now the same through each ball? What does the result say about salts and hexane?
:::

::: exercise exr:cro-what-next {level=3 kind=context}
Two neutral molecules react in water at 25 °C with $k = 3.0 \times 10^{9}$ L/(mol s). The activation energy is 21 kJ/mol. A friend says: "Below the limit, so the act sets it." Another one says: "An activation energy like that of the water, so the way sets it."

Who is right? Plan the next measurement. Say what you change, what each of the two would expect as a number, what the balance of way and act expects, and how sure each constant must be so that the measurement can decide. Then name one thing that could fool you, and what you do about it.
:::
