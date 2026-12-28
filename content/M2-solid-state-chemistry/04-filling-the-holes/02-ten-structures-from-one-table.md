---
title: Ten structures from one table
---

Two stacks, two kinds of holes, and a share that is filled. With these three choices you can write a table, and ten well-known crystals drop into its fields.

## The formula comes for free {#sec:hol-formula-free}

Call the ions of the stack X and the guests M. Fill all large holes. There is one for each ball, so the formula is MX. Fill all small holes. There are two for each ball, so the formula is M₂X. Half of the small holes give MX again.

You did not need a cell for this. The formula follows from the share, because the holes are counted for each ball (@der:hol-two-and-one).

::: definition def:hol-structure-type (Structure type) {lean="none: a definition, with nothing to prove"}
A [[structure-type]] is a pattern of places that many compounds share. The atoms and the edges of the cell differ from one compound to the next, but the places, their neighbours and the symmetry are the same. A **structure type** has the name of one well-known member, for example rock salt.
:::

So "magnesium oxide has the rock salt type" is a short sentence with much in it. There is no sodium and no chloride in magnesium oxide. The pattern is meant.

::: figure fig:hol-table-of-fillings {fig=m2-04-table-of-fillings width=1}
Ten structures in one table: which holes are filled, and in which stack. "Not one of our ten" means that we leave the field open, and not that no such crystal exists.
:::

Go through @fig:hol-table-of-fillings once from the top to the bottom. The rest of this section visits its fields.

## All large holes: salt and nickel arsenide {#sec:hol-all-large}

Chloride in the cubic stack, sodium in all large holes: that is salt. Each sodium has six chloride neighbours. And each chloride has six sodium neighbours, because the numbers of M and X are equal.

::: figure fig:hol-fill-the-cube {fig=m2-04-fill-the-cube width=1 interactive=fill-the-cube}
The same stack three times. Left: all large holes are filled, and it is salt. Middle: half of the small ones, sphalerite. Right: all small ones, lithium oxide. In the moving figure you fill the holes one by one.
:::

Do the same with the hexagonal stack, and you get nickel arsenide, NiAs [@cod9008902]. The formula is the same, and each nickel has six arsenic neighbours as well. (Compounds of arsenic are poisonous [@epaarsenicrule2001]. Here it is only a structure.) So is it nearly salt?

Look at the filled holes from the side (@fig:hol-salt-and-nickel-arsenide). In salt they change their column from floor to floor. In nickel arsenide they stand straight above each other, and two octahedra share a whole face. From nickel to nickel it is only 250 pm. That is hardly more than from nickel to arsenic, 243 pm.

::: figure fig:hol-salt-and-nickel-arsenide {fig=m2-04-salt-and-nickel-arsenide width=1}
All large holes filled, in the cubic stack and in the hexagonal one. Beside each stack are two of its octahedra: in salt they share an edge, in nickel arsenide a face.
:::

Two ions with strong charges repel each other, and here they are close. Metal atoms that share electrons are held together by it. So you find the rock salt type among oxides and halides, and the nickel arsenide type among compounds of metals with sulfur, arsenic or antimony, which often look like metals themselves. The stack of these compounds is far from ideal, too. Hard balls ask for $c/a = 1.633$ (see @eq:ccp-axis-ratio), and nickel arsenide has 1.391.

## Half of the small holes: two zinc sulfides {#sec:hol-half-small}

Zinc sulfide has more than one structure. In sphalerite the sulfide ions make the cubic stack [@cod9000107], in wurtzite the hexagonal one [@cod1100044]. In both, zinc sits in every second small hole: always in the one straight above a sulfide ion of the lower layer (@fig:hol-two-zinc-sulfides).

::: figure fig:hol-two-zinc-sulfides {fig=m2-04-two-zinc-sulfides width=1}
Sphalerite and wurtzite from the side. The rule for the filling is the same: one zinc straight above each sulfide. Only the letters of the stack differ.
:::

Each zinc has four sulfide neighbours in both, and each sulfide four zinc neighbours. A chemist who asks only for the nearest neighbours sees no difference. The long stacks of zinc sulfide in the data lab of Chapter 3 were mixtures of these two (@sec:ccp-lab-letters).

Why every *second* hole and not any half of them? Fill the holes above the balls only, and no two filled holes share more than a corner. That keeps the zinc ions far apart, one full step $d$.

## All small holes: fluorite and its mirror {#sec:hol-all-small}

Fill all eight small holes of the cube. If oxide makes the stack and lithium is the guest, you get Li₂O [@cod4121514]. Each lithium ion has four oxide neighbours. Each oxide ion has eight lithium neighbours, at the corners of a cube.

Now exchange the parts. Let the *positive* ion make the stack. Calcium sits on the corners and faces, fluoride in all small holes, and the formula is CaF₂. This is fluorite (@fig:hol-fluorite-and-its-mirror).

::: figure fig:hol-fluorite-and-its-mirror {fig=m2-04-fluorite-and-its-mirror width=1}
The same places with the parts exchanged. In fluorite the positive ions make the stack, in lithium oxide the negative ones. Some books call the right one the antifluorite type.
:::

Is calcium "a packed ball" in fluorite? No. Calcium ions are not large, and they do not touch each other. They lie 386 pm apart. What stays is the *pattern* of the stack. This is true for nearly all structures of this chapter, and it is worth a line of its own:

> **Stack means pattern.** "Fluorite is a cubic stack of calcium" says where the ions are. It does not say that they touch.

You could also look at fluorite from the side of fluoride. The fluoride ions sit at the corners of small cubes, and calcium is in every second cube. Both descriptions are right. Take the one that helps with your question.

::: example ex:hol-fluorite (From the edge to the distance)
The cube of fluorite has the edge 546.3 pm at room temperature [@cod2300449]. How far is it from calcium to fluoride, and what do the radii say?

*Distance.* A small hole is a quarter of the space diagonal away from a corner:
$$ \tfrac{\sqrt3}{4}\cdot\qty{546.3}{pm} = \qty{236.6}{pm} . $$

*Radii.* Calcium has eight fluoride neighbours, so we take its radius for eight, 112 pm. Fluoride has four, and its radius for four is 131 pm. The sum is 243 pm (@sec:hol-company explains where the numbers are from).

*Check.* The measured distance is 2.6 percent smaller than the sum. That is a fair agreement for numbers that were made for hundreds of crystals at once. With the radii for six neighbours, 100 and 133, the sum is 233 pm, which is 1.5 percent too small. Both fit about equally well here, so one crystal cannot tell us which is better.
:::

And the hexagonal stack with all small holes filled? The field in the table has a cross. You know why from @sec:hol-near-holes. The small holes come in pairs there, only $0.408\,d$ apart. With oxide balls that would be less than 135 pm between two lithium ions. Ions of one charge do not go there.

## A part of the large holes {#sec:hol-part-large}

What if the guests have more charge? A cadmium ion has the charge +2 and an iodide ion only −1. So there can be only one cadmium for two iodides, and half of the large holes must stay empty. Which half?

Nature has several answers. One is to fill a floor completely and leave the next one empty. In the hexagonal stack this gives cadmium iodide [@cod9009138], in the cubic stack cadmium chloride [@cod9009125]. The crystal is then a pile of sandwiches, and @sec:hol-sandwich looks at what this means. (Compounds of cadmium are poisonous [@atsdrcadmium2026].) Another answer is to fill half of each floor, in rows. Rutile comes from this, a little bent (@sec:hol-rutile).

With aluminium and oxygen the charges are +3 and −2. The formula must be Al₂O₃. So two thirds of the large holes are filled. This is corundum, in a hexagonal stack of oxide [@cod1000017]. Red and blue corundum are called ruby and sapphire.

You see that the charges set the *share*, and the share sets the formula. The charges do not say *which* holes are filled.

| Structure type | Stack | Holes filled | Neighbours of M, of X |
| ----------------------- | --------- | --------------------- | ------: |
| rock salt, NaCl | cubic, Cl | all large | 6, 6 |
| nickel arsenide, NiAs | hexagonal, As | all large | 6, 6 |
| cadmium chloride, CdCl₂ | cubic, Cl | large, every second floor | 6, 3 |
| cadmium iodide, CdI₂ | hexagonal, I | large, every second floor | 6, 3 |
| corundum, Al₂O₃ | hexagonal, O | two thirds of the large | 6, 4 |
| sphalerite, ZnS | cubic, S | half of the small | 4, 4 |
| wurtzite, ZnS | hexagonal, S | half of the small | 4, 4 |
| lithium oxide, Li₂O | cubic, O | all small | 4, 8 |
| fluorite, CaF₂ | cubic, Ca | all small, by F | 8, 4 |
| caesium chloride, CsCl | no close packing | the middle of a cube | 8, 8 |

The last column has a check in it. Count the contacts from both sides. In Al₂O₃ two aluminium ions with six neighbours make 12 contacts, and three oxide ions with four make 12 as well. It must always fit.

## The one that does not fit {#sec:hol-caesium}

The last row is different. In caesium chloride there is no close packing at all. The chloride ions sit only at the corners of a cube, and caesium is in the middle, with eight neighbours [@cod9008789].

::: figure fig:hol-caesium-is-too-big {fig=m2-04-caesium-is-too-big width=1}
Why no close packing? Left: the cell. Middle: a caesium ion over a large hole of a chloride stack, drawn to scale. It would cover parts of its neighbours. Right: the cut through the cube of eight, where it fits.
:::

Caesium ions are nearly as large as chloride ions. A large hole is much too small for them (@fig:hol-caesium-is-too-big). If you push the six neighbours apart until the guest fits, the stack has become so loose that another pattern is better, one with more neighbours for everyone.

So the table is not a law of nature. It is a good way to sort. It works well as long as one kind of ion is much larger than the other.

::: figure fig:hol-check-name-the-type {fig=m2-04-check-name-the-type width=1}
For the check: four stacks from the side.
:::

::: check chk:ten-structures-from-one-table
1. Name the structure types 1 to 4 in @fig:hol-check-name-the-type. For the first one two names are possible. What decides between them?
2. An oxide has a cubic stack of oxide ions. Magnesium fills one eighth of the small holes, and aluminium half of the large ones. What is the formula? Check it with the charges.
3. Count the contacts in CdI₂ from both sides.
:::
