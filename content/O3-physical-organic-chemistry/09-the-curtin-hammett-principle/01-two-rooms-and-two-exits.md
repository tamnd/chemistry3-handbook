---
title: Two rooms and two exits
---

Before any energy, count people. Take 100 guests, 90 of them in room A and 10 in room B. The exit of room A lets out 1 of 100 of those who stand in the room, in each minute. The exit of room B lets out 45 of 100. These numbers are a model.

## Share times speed {#sec:cuh-share-times-speed}

How many go in the first minute? From room A it is 1 % of 90, or 0.9 guests. From room B it is 45 % of 10, or 4.5 guests. So five leave through B for each one who leaves through A, although nine of ten guests stand in A.

::: figure fig:cuh-count-at-the-exits {fig=o3-09-count-at-the-exits width=1}
Model with a fixed seed. A thousand guests, the door wide open. Left, the rooms at the start. Right, after some time: the rooms still have nine to one, and outside it is one to five.
:::

And in the second minute? If the door is wide, the guests mix again before anybody else leaves. Fewer are left, but again nine of ten of them are in A. So the count is again share times speed, with the same shares and the same speeds. The ratio outside is 1 to 5 in the first minute, in the second, and at the end (@fig:cuh-count-at-the-exits). That is a mark of the wide door: *the ratio of the products does not change during the run.*

Now you see that neither the many nor the fast must win. What counts is the product of both numbers.

::: figure fig:cuh-many-slow-few-fast {fig=o3-09-many-slow-few-fast width=1}
Model. Four pairs of rooms with a wide door. The length of a bar is the share, its height is the speed, and its area is the traffic.
:::

In the first row of @fig:cuh-many-slow-few-fast the two exits are equal, and the full room wins. In the second row the empty room is 99 times as fast, and it is a draw. In the third row it is a thousand times as fast, and it wins by ten to one. The fourth row is the hall from above.

How fast must the rare shape of the opening page be? Its share is 0.5 %, and 95 % of the product comes from it. So its share times its speed is 19 times that of A:
$$ \frac{0.005 \times k_\mathrm{B}}{0.995 \times k_\mathrm{A}} = \frac{95}{5}, \qquad \frac{k_\mathrm{B}}{k_\mathrm{A}} = 19 \times 199 = 3781. $$
A factor of nearly four thousand sounds wild. You will see in the next section that it is a difference of 20 kJ/mol between two hills, and that is an ordinary number.

## From rooms to molecules {#sec:cuh-rooms-to-molecules}

Now replace the words. A room is a valley, for example a [[conformer|conformer]] of a molecule. The door is the pass between two conformers. An exit is a reaction that this shape can do, over its own pass. Outside stand the products.

| In the hall | In the flask |
| --- | --- |
| guests in room A and in room B | concentrations of the shapes A and B |
| the door | A ⇌ B, a turn or a flip |
| the exit of A, the exit of B | constants $k_\mathrm{A}$ and $k_\mathrm{B}$ of two reactions |
| people outside, who do not come back | the products, called P~A~ and P~B~ |

Three things must be true before you may count like this. First, the door is much faster than both exits. Then the shapes keep their balance during the whole run. Second, nobody comes back in, so the products are made for good. Third, the two groups outside are really different. If both exits gave the same product, you could not tell them apart.

Is the first condition a rare case? No, it is the usual one. A single bond turns many thousand million times in a second, because its hill is only 10 to 20 kJ/mol high. A reaction that you can follow with a clock takes seconds or hours. Between two shapes that differ by a turn the door is nearly always wide open. It is different for flips with high hills, and for two forms of a catalyst that must let go of something first. @sec:cuh-between has these.

One warning about the picture. Guests may like a room. Molecules do not like or choose anything. A molecule is in shape B now and in shape A a moment later, because it was hit. And no molecule "waits in A for its turn". If you ask a single molecule of product P~B~ where it was before, the answer is: in A for most of its life, in B at the last moment.

::: check chk:two-rooms-and-two-exits
@fig:cuh-check-who-leaves-where has three halls. In each picture the shares stand in the rooms, and the number at an exit tells how many of 100 people in the room leave in a minute.

1. Which ratio do you find outside of hall X, at the end?
2. In hall Y there is a wall in place of the door. Which ratio do you find at the *very* end, when all have left?
3. In hall Z both exits are equal. Does the ratio outside tell you the shares in the rooms?
4. In hall X you ask people outside the exit of B: "In which room did you spend most of the evening?" What do they say?
:::

::: figure fig:cuh-check-who-leaves-where {fig=o3-09-check-who-leaves-where width=1}
For the check questions. Hall X and hall Z have a wide door. Hall Y has a wall.
:::
