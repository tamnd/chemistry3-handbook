# crystallize

What do you get back when a solid is crystallized again and again, and how clean is it? The program is for Sections 7.2 to 7.4 of F2 (docs/plan/volumes/F2.md, Chapter 7). It keeps the books of the product and of the dirt.

**This is a sum on paper, and no recipe.** A chemist who works with boiling water and benzoic acid needs more than masses.

The solubilities are measured: four tables of Seidell 1919, the same as in `data/F2/solubility-curves`. Between two rows the program takes a straight line. The dirt is invented.

One round goes like this:

1. The solid dissolves in the hot water. If the water cannot hold it, the program stops with an error.
2. In the cold the water keeps as much product as the curve allows, and the rest comes out as crystals.
3. The dirt stays in the liquid. Two flags change that. With `-holds` the cold water has a limit for the dirt too, and what is over the limit falls out with the crystals. With `-fits D` a part of the dirt sits inside the crystals: the dirt for each gram of product is D times that in the liquid.
4. The crystals keep a film of mother liquor. What is dissolved in the film stays on them when it dries.
5. Each wash mixes with the film and thins out its dirt. It also fills itself with product from the crystals.

A later round starts with less solid and takes less water, film and wash in the same proportion.

What it leaves out: time, so it does not know that fast cooling shuts dirt into the crystals; the product that stays in the paper and on the glass; the change of the solubility by the dirt; and a wash dissolves none of the dirt that is solid. The ratio D is one number for all of the cooling, and a real one has to be measured. Epsom salt is not there, because its crystals take water along. The dirt does not count as product, so with 0.1 g of dirt the yield starts from 1.9 g.

## Run

```sh
cd sims
go run ./F2/crystallize
go run ./F2/crystallize -fits 0.01 -washes 5
go run ./F2/crystallize -fits 0.01 -water 100 -out /tmp/crystallize
go run ./F2/crystallize -solid sugar -mass 260.4 -dirt 0 -water 100 -hot 50 -cold 20 -film 0 -rounds 1
```

Flags: `-solid` (`benzoic`, `salicylic`, `salt` or `sugar`), `-mass`, `-dirt`, `-water`, `-film`, `-wash` (grams), `-hot`, `-cold` (°C), `-holds` (grams of dirt in 100 g of cold water), `-fits`, `-rounds`, `-washes` and `-out` (the output folder).

The command prints the product, the yield and the dirt after each round. With `-out` it writes them to `rounds.csv`.

## Tests

- The numbers of the chapter: 56.5 g of sugar and 0.85 g of salt from the two glasses, 18.4 g from the smaller one, benzoic acid from 50, 100 and 200 g of water, 0.006 g of dirt in the film, 0.017 g of product in one wash, and three check questions.
- In 2000 random rounds the crystals, the film, the mother liquor and the washing water add up to the start to 1e-12 g, for the product and for the dirt.
- The dirt that fits has the ratio D, and with D = 1 the crystals are as dirty as the raw solid.
- With no dirt inside, n rounds leave the share (film/water)^n.
- The four curves are the tables in the data folder. This test is skipped when the folder is not there.
