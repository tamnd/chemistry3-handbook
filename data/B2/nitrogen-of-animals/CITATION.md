# Citation

In which form six animals give off their nitrogen. The table is our own. Each row has the numbers of one paper, taken from its abstract:

- tambaqui, a fish of the Amazon: Wood and others 2017, [doi:10.1007/s00360-016-1027-8](https://doi.org/10.1007/s00360-016-1027-8), reference `wood2017tambaqui`
- rainbow trout: Kajimura and others 2004, [doi:10.1242/jeb.00901](https://doi.org/10.1242/jeb.00901), `kajimura2004`
- Chinese soft-shelled turtle: Lee and others 2007, [doi:10.1007/s00360-006-0105-8](https://doi.org/10.1007/s00360-006-0105-8), `lee2007turtle`
- dairy cow: Bristow, Whitehead and Cockburn 1992, [doi:10.1002/jsfa.2740590316](https://doi.org/10.1002/jsfa.2740590316), `bristow1992`
- goose: Robin and others 1987, [doi:10.1007/bf00691834](https://doi.org/10.1007/bf00691834), `robin1987`
- laying hen: Krogdahl and Dalsgard 1981, [doi:10.3382/ps.0602480](https://doi.org/10.3382/ps.0602480), `krogdahl1981`

We read the abstracts through Europe PMC on 2026-12-25. No paper was opened.

## Files

- `extract/shares.csv`: one row for each animal, with the share of the nitrogen in percent. A cell is empty when the abstract has no number for it. The columns `low` and `high` are the ends of a range.
- `fetch.py` checks that no row has more than 100 percent. With a folder it gets the abstracts again and looks for the numbers in them.

## Uncertainty

- The six papers did not measure the same thing. Two have the urine only, and four have all nitrogen that the animal gave off.
- The turtle was measured after a meal. The goose was fed and the tambaqui was not.
- The abstracts give no error for the shares. The ranges of the trout are those of fed and hungry fish together.
- Only one kind of animal stands for each group. The choice is ours: we took animals whose abstracts have numbers.
- An agent copied the numbers, and a program found them again in the abstracts.
