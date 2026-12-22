---
title: Three Slips with Codes
---

Three ideas about these codes sound right and cost people time. Teachers meet them, but we looked for a study that counts them and found none. So we do not say how common they are. Answer each question before you read on.

::: misconception mis:smi-one-line (One molecule, one SMILES?)
Two students hand in a line for propan-2-ol. One wrote `CC(O)C`, the other `OC(C)C`. The teacher has `CC(C)O` in her book. How many of the three are wrong?

None. A name such as propan-2-ol is made so that there is only one, and it is easy to expect the same of a line. But the rule of @def:smi-smiles gives a way to write and no place to begin. Propan-2-ol has six lines without needless signs, aspirin has 304.

What is unique is the *canonical* line, and only inside one program (@sec:smi-breaks). So when two lines differ, you know nothing yet. Draw both, or give both to the same program and compare what comes out.
:::

::: misconception mis:smi-key-back (Can a key be read back?)
A message says only MWOOGOJBHIARFG-UHFFFAOYSA-N. You have a pencil and no network. What can you draw?

Nothing at all. You can say that the source gave no hand, and that the InChI counts no $\ce{H+}$ added or lost. That is the end of it. With a network you find vanillin in a second, and this looks as if somebody had read the key. In truth somebody had made the key of vanillin before and put it on a list.

You can prove that no program will ever read keys. Take a chain of 80 carbons. Each of the 78 carbons between the ends carries a methyl group or none, and that makes $2^{78}$ patterns. A molecule can be read from both ends, so it is counted at most twice, and there are at least $2^{77}$ different molecules. The first part of a key has room for $2^{65}$ (@sec:smi-chance). So some first parts must belong to more than four thousand of these chains at once, and no one can tell from the letters which of them was meant.

If you want somebody to *draw* your molecule, send a SMILES or an InChI. A key is for somebody who has the list.
:::

::: misconception mis:smi-cas (What does a CAS number tell about the molecule?)
Stearic acid, which is in soaps and candles, has the number 57-11-4. Urea, a fertilizer, has 57-13-6 [@pubchem2026]. What do the two have in common?

You find nothing in the molecules. The numbers stand close together because the two came into the register close together, as neighbours in a queue. Now the other way round. The two hands of carvone, spearmint and caraway, are as near to each other as two substances can be. Their numbers are 6485-40-1 and 2244-16-8.

There are series that look like a system. Propan-2-ol has 67-63-0 and acetone has 67-64-1, and both are solvents with three carbons. A list of solvents may have come in together. Still, the number does not say so. It has one digit that you can calculate, the last one, and that digit tests your typing (@sec:smi-cas).
:::
