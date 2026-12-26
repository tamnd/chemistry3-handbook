---
title: The same row or nothing
---

Two atoms come near each other. One of them has a round cloud, an s orbital. The other one has a p orbital that stands across the line between them, with its plus half above and its minus half below. The clouds touch. They even lie inside each other for a good part. Do they make a bond?

## Touching is not enough {#sec:cmb-touch}

Look at the space where both clouds are. At a point above the line the product of the two waves is plus times plus. At the same distance below the line it is plus times minus, with the same size. For each point above there is one below that cancels it. The sum over all space is zero, and it stays zero when you push the atoms closer together.

::: figure fig:cmb-cannot-meet {fig=f7-10-touches-but-cannot-meet width=1}
A round cloud beside a p cloud that stands across. Each bit of the product above the line has its opposite below the line.
:::

P1 gave this sum a job: it says how much one wave is like the other one, and if it is zero the two do not combine (@sec:waves-add-or-cancel). Q1 calls it the overlap and computes it for two round clouds (@der:ion-overlap):
$$ S = \int f \, g \, \mathrm{d}V . $$

Now turn the p orbital until it lies along the line, with its plus half toward the ball. The ball meets mostly plus. Nothing cancels it, and the overlap is not zero.

::: figure fig:cmb-two-that-meet {fig=f7-10-two-that-meet width=1}
Two pairs that can meet. A ball with a p cloud along the line, and two p clouds side by side.
:::

What happens between the two positions? Let the ball go round the p cloud on a circle. A p orbital is an arrow, and an arrow at the angle $\theta$ has the part $\cos\theta$ along the line and the part $\sin\theta$ across it. The part across gives nothing. So the overlap is
$$ S(\theta) = S_0 \cos\theta , $$ {#eq:cmb-cosine}
where $S_0$ is the overlap on the axis. On the way from the plus end of the arrow to its minus end it is zero at one place only, at 90°. On the way back it is zero once more, at 270°. Two degrees away from such a place it is 3 percent of $S_0$. This is small, but it is not nothing.

::: figure fig:cmb-round-the-p {fig=f7-10-overlap-of-equal-rows width=1 interactive=overlap-of-equal-rows}
A ball goes round a p cloud at a fixed distance. The overlap follows the cosine. At 90° and at 270° a mirror holds the ball and exchanges plus and minus of the p cloud. Only at these two places the overlap is zero.
:::

What is special about 90°? At this place there is a mirror plane that contains the ball and cuts the p cloud between its halves. The ball does not change under this mirror, and the p cloud changes its sign. The two behave differently under one move. That is the whole reason.

## One sentence for all pairs {#sec:cmb-same-row}

::: proposition prop:cmb-same-row (The same row or nothing) {lean="none: it follows from the mean over the moves and from the product of rows"}
Let $f$ and $g$ be orbitals of a molecule, and let each belong to one row of its table. If the rows are different, then the overlap $\int f g\,\mathrm dV$ is zero. The energy of interaction $\int f \hat H g\,\mathrm dV$ is zero too. The two orbitals do not combine, at any distance.

If the rows are the same, both numbers *may* be different from zero.
:::

::: derivation der:cmb-same-row (Why different rows give zero) {lean="none: four steps on the page"}
**An integral does not care about a move.** Turn or mirror both clouds together. The sum over all space is the same sum in another order. So $S$ is equal to its own mean over all $h$ moves.

**The mean goes inside.** The mean of the integral is the integral of the mean of the products $fg$.

**The mean keeps only what stays.** The products of the members of row $i$ with the members of row $j$ are a set of functions, and its characters are the products of the characters (@def:apt-row-times-row). The mean over all moves is zero unless the row of ones is in this set (@prop:chr-mean-is-zero).

**The row of ones needs twice the same row.** That was @prop:apt-only-with-itself. If $i$ and $j$ are different, the mean of $fg$ is zero, and so is $S$.

**With the energy.** The operator $\hat H$ of the energy contains the places of the nuclei, and a move of the molecule carries equal nuclei into each other. So no move changes $\hat H$. The function $\hat H g$ belongs to the same row as $g$, and the four steps work again.
:::

*This is proved for all groups whose tables you can trust.* It leans on the right angles of the rows, which you check in each table. Chapter 9 has the sentence in its general form, and it uses it for light. Here it decides about bonds.

There is a small addition for pairs. The rows $\mathrm{E}$ and $\mathrm{T}$ hold two or three functions at a time, such as $x$ and $y$. Then the $x$ of one set meets only the $x$ of the other set and never its $y$. If a mirror keeps $x$ and reverses $y$, you can see it at once: the two behave differently under this one move.

::: figure fig:cmb-rows-on-both-sides {fig=f7-10-rows-on-both-sides width=1}
The orbitals of the oxygen atom in water at the left, the two combinations of the hydrogen atoms at the right, sorted by rows. Only equal rows face each other. One orbital of oxygen has nobody on the other side.
:::

## How to use it {#sec:cmb-how-to-use}

You do not need the whole table for one pair. Look for *one* move of the molecule that keeps the first cloud and reverses the second. If you find it, you are done: the pair gives zero.

::: example ex:cmb-one-move-is-enough (One move is enough)
Two equal atoms stand on the $z$ axis. Can an s orbital of the left atom meet the d orbital $xz$ of the right one?

Take the mirror $yz$. It reverses $x$ and keeps $y$ and $z$. Both atoms lie in it and stay. The s orbital does not change. The function $xz$ goes to $-xz$. One move keeps the first and reverses the second. The overlap is zero.

Can the s orbital meet $x^2 - y^2$? Both mirrors keep it, since squares do not notice a sign. Look for another move. A quarter turn about the $z$ axis carries $x^2$ into $y^2$ and $y^2$ into $x^2$. So it reverses $x^2 - y^2$, and it keeps the round cloud. The overlap is zero again.
:::

The second half of the example has a warning in it. If the first two moves find nothing, it does not follow that the pair can meet. You must have looked at all moves, or at the table.

::: misconception mis:cmb-touch (Orbitals combine when they touch)
**The idea:** Two clouds of neighbouring atoms lie in each other. So they combine, and there is a bond.

**What is true:** The overlap is a sum with signs. If one move of the molecule keeps one cloud and reverses the other, plus and minus are equally large, and the sum is zero at each distance (@sec:cmb-touch). The other direction is true: clouds that are far apart have nearly no overlap, also in the same row. So the row says whether they *may* combine, and the distance says how much. We know of no study on this slip.
:::

::: figure fig:cmb-error-neighbours {fig=f7-10-error-neighbour-only width=0.95}
At the left the idea of an orbital between each two neighbours that touch. At the right the same three atoms with their signs.
:::

::: figure fig:cmb-check-twelve {fig=f7-10-check-can-they-meet width=1}
For the check: twelve pairs of clouds on two equal atoms.
:::

::: check chk:cmb-twelve
1. In @fig:cmb-check-twelve the atoms stand on the $z$ axis. Which of the twelve pairs give zero? For each of these name one move that shows it.
2. The ball of @fig:cmb-round-the-p stands at 60°. How large is the overlap, compared with the one on the axis?
3. Two orbitals belong to the same row, and still they hardly combine. Give a reason that is not symmetry.
4. Why is $\int f \hat H g\,\mathrm dV$ zero for two different rows? Which property of $\hat H$ do you need?
:::
