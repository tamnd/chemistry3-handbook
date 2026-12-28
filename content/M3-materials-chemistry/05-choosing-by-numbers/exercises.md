---
title: Problems
---

Unless a problem says something else, take the values of the tables in this chapter. The pole of the bet lies on supports 0.50 m apart, carries 100 N in the middle and bends by 10 mm at most. All prices are invented. All problems are for paper. Nothing has to be bent, loaded or cut.

## First steps

::: exercise exr:idx-order-for-a-rod {level=1 kind=computation}
A rod is pulled. It must be stiff and light. Here are five solids.

| Solid | $E$ / GPa | $\rho$ / g cm⁻³ |
| --- | ---: | ---: |
| steel 1025 | 200 | 7.86 |
| copper, annealed | 110 | 8.92 |
| dense alumina | 416 | 3.98 |
| white oak, along the grain | 12.3 | 0.76 |
| nylon 66 | 2.93 | 1.15 |

1. Compute $M_1$ for all five, and put them in order.
2. A rod of steel for this job has 50 g. How heavy is the rod of each other solid?
3. The best one of the five is almost never used for such a rod. Give a reason that is not in the table.
:::

::: exercise exr:idx-free-size-of-four {level=1 kind=context views=true}
Four parts:

- *a*: a spoke of a wheel, which is pulled. Its section is free.
- *b*: a board for books. Its length and depth are fixed, and its thickness is free.
- *c*: a fishing rod, round and full. Its radius is free.
- *d*: a bar with a square section on two supports. The side of the square is free.

1. Draw the section of each part twice, once as it is, and once with twice the mass. Which way does it grow?
2. By which factor does the stiffness grow in each case?
3. Write the index for each part.
4. Two of the four have the same index though their sections look different. What do they have in common?
:::

::: exercise exr:idx-pole-of-copper {level=1 kind=computation}
A third friend comes with copper, $E = 110$ GPa, $\rho = 8.92$ g/cm³, and a yield strength of 70 MPa.

1. How thick and how heavy is a full round pole of copper that is stiff enough? The titanium alloy has the same modulus. Use this to save work.
2. What is the stress at its skin? Does the pole come back?
3. How thick must it be to be strong enough, and what is its mass then?
4. How many times the mass of the pole of pine is this?
:::

::: exercise exr:idx-longer-bridge {level=1 kind=estimation}
In an invented run of @lab:idx-folded-bridge a strip with waves lies over an opening of 20 cm. It touches the table with the 16th coin.

1. The same strip now lies over an opening of 25 cm. By which factor does its stiffness fall?
2. After how many coins do you expect it to touch the table?
3. And over an opening of 16 cm?
4. Name two things that this estimate leaves out.
:::

## Two ideas at once

::: exercise exr:idx-plate-at-its-edge {level=2 kind=derivation}
A flat shelf is held by the wall at one edge only. A load $F$ hangs at the free edge. Its length away from the wall is $L$, its width along the wall is $b$, and only the thickness $t$ is free. The books on beams give $S = 3EI/L^3$ for this case, with $I = bt^3/12$.

1. Take out the thickness, and write the mass.
2. Which index do you get?
3. A shelf on two supports with the same $L$, $b$ and $t$ has $S = 48EI/L^3$. By which factor must the held shelf be thicker, to be equally stiff?
4. What does this tell you about the indices? Which words in the four lines may change, and the index stays?
:::

::: exercise exr:idx-shelf-and-oar {level=2 kind=context}
::: figure fig:idx-problem-oar {fig=m3-05-problem-shelf-and-oar width=1}
A shelf and an oar. The blue arrows are loads.
:::

You have three materials: pine, the aluminium alloy 6061-T6 and carbon fibre in resin. All poles and plates are full, and the fibres lie along the part.

1. Write the four lines for both parts. Both must be light and stiff.
2. Put the three materials in order for each part.
3. By how many percent is the winner lighter than the next one, for each part?
4. For the oar, find a limit that throws out one of the three for a reason that is not stiffness, strength, mass or price.
:::

::: exercise exr:idx-strong-shelf {level=2 kind=derivation}
A shelf on two supports carries a load $F$ in the middle. It need not be stiff, but it must not break. For a flat section the stress at the skin is $\sigma = \dfrac{(FL/4)(t/2)}{I}$ with $I = bt^3/12$. Only $t$ is free.

1. Write $\sigma$ with $F$, $L$, $b$ and $t$ only, and check the unit.
2. Take out the thickness, and find the index.
3. Pine bears 65 MPa and white oak 105 MPa when they are bent. Which of the two gives the lighter shelf?
4. Compare the root with the one of the strong pole. Does it fit with the rule "the more the free size helps, the more a light material is worth"?
:::

::: exercise exr:idx-two-on-one-line {level=2 kind=data}
On the map the aluminium alloy 6061-T6 and window glass lie almost on one line of the slope 2. Take $E = 63.1$ GPa, $\rho = 2.53$ g/cm³ and a strength of 41 MPa for the glass.

1. Compute $M_2$ for both. Which one would give the lighter pole for the bet, and by how many percent?
2. Compute the stress at the skin of the pole of glass. The formula of @ex:idx-tube helps: at equal bending the stress goes with $E\,r$.
3. What happens to the pole of glass?
4. How heavy must a pole of glass be to be strong enough? Why would you still not sleep under it?
:::

::: exercise exr:idx-half-the-wall {level=2 kind=computation}
The tube of @ex:idx-tube has a wall of a tenth of its outer radius. Take a wall of a twentieth, and keep the stiffness of the full rod, which has 9.39 mm, 93.8 g and 154 MPa.

1. How wide is the tube, and how thick is its wall?
2. What is its mass?
3. What is the stress at its skin? How far is it from the 248 MPa that the alloy bears?
4. Somebody wants to halve the wall once more. Which *two* limits do you name?
:::

::: exercise exr:idx-titanium-sentence {level=2 kind=context}
In an advertisement you read: "Titanium is stronger than steel, so everything gets lighter with it."

1. Compare the titanium alloy Ti-6Al-4V with steel 1025 for a rod in a pull that must be stiff.
2. For a full round pole that must be stiff.
3. For a full round pole that must be strong.
4. Compare it with the aluminium alloy for the jobs 2 and 3.
5. Write the sentence new, so that it is true.
:::

## A long evening

::: exercise exr:idx-stores-a-push {level=3 kind=derivation}
A spring stores the work that you put into it. A rod with the section $A$ and the length $L$ is pulled until its stress is $\sigma$. It must come back, so the stress may go up to $\sigma_\mathrm{y}$ and no further.

1. Show that the stored work is $\tfrac12 \sigma^2 A L/E$.
2. Find the index for much work in little mass. There is no free size left to take out. Why?
3. Compute it for steel 1025, the titanium alloy, pine and carbon fibre in resin, in kJ/kg. For the last two take the stress at which they break.
4. In this index a *small* modulus is good. Say in plain words why.
5. Bows were made of wood for thousands of years. What does your list say about it?
:::

::: exercise exr:idx-load-takes-over {level=3 kind=derivation}
A full round pole must be stiff (a load $F$ bends it by $\delta$ at most) and strong. In @fig:idx-load the two lines cross.

1. At the crossing the pole is just stiff enough and just strong enough. Use @eq:idx-skin-bend to find its radius there.
2. Put this radius into @eq:idx-skin, and show that $F^* = \dfrac{\pi\,\sigma_\mathrm{y}^4 L^5}{1728\,E^3\delta^3}$.
3. Compute $F^*$ for steel 1025 and for the aluminium alloy, with $L = 0.50$ m and $\delta = 10$ mm.
4. The pole of steel gets twice as long and may bend by twice as much. What is $F^*$ now?
5. Draw, on paper with powers of ten, the two lines for steel. Mark the bet.
:::

::: exercise exr:idx-foam-core {level=3 kind=computation views=true}
A panel has two sheets of the aluminium alloy, each 0.50 mm thick, and between them 10 mm of the foam of polystyrene F2, with 0.048 g/cm³ and a modulus of 0.0052 GPa. It is 100 mm wide. The three layers are glued.

1. Draw the section. Where is the mass, and where is the stiffness?
2. The middle of each sheet lies 5.25 mm from the middle of the panel. Estimate $EI$ of the panel from the two sheets alone.
3. How large is the share of the foam? Its section has $I = bc^3/12$ with $c = 10$ mm.
4. What is the mass of one metre?
5. A plate of the alloy alone shall have the same $EI$ at the same width. How thick and how heavy is it?
6. What does the foam do, if it is not stiff? What happens to the panel when the glue lets go?
:::

::: exercise exr:idx-leg-of-a-table {level=3 kind=data}
A leg of a table is a full round rod that is pressed along its length. A slender leg does not break when the load is too large. It steps aside, at the load $F = \pi^2 E I/L^2$.

1. Take out the radius, and show that the index is the one of the pole.
2. Compute the mass and the price of a leg for six materials, relative to steel. The invented prices for one kilogram are: steel 1025 1, aluminium alloy 3, magnesium alloy 6, titanium alloy 25, pine 2, white oak 4.
3. Which ones are beaten in both aims?
4. The leg of steel has a diameter of 10 mm. The owner wants no leg thicker than 15 mm. Who is out? Who stands on the edge of the good choices now?
5. Write a choice with its reason, its price and its doubt.
:::

::: exercise exr:idx-how-large-an-error {level=3 kind=estimation}
For the pole of the bet the magnesium alloy ($M_2 = 3.78$) comes before the aluminium alloy (3.05), and pine (6.59) before both.

1. Suppose that the density is right. How wrong must the modulus of the magnesium alloy be, so that the two metals change places?
2. And how wrong must the modulus of the pine be, so that it comes after magnesium?
3. Now suppose that the modulus is right. How wrong must the density be in both cases?
4. Real sticks of one kind of wood differ a lot. Suppose that their moduli lie between half and one and a half times the mean. Is the second friend's bet safe?
5. Which number would you measure first, if you had time for one only?
:::
