# The programs of Chemistry 3.0

The folder `examples` has the programs of the books, most of them from volume F5, *Programming and Data for Chemists*. The folder `data` has the measurements that they read.

You need Go, from <https://go.dev/dl/>, and nothing else.

1. Unpack the whole file. Leave `examples` and `data` side by side, because the programs look for the data in `../data`.
2. Open a terminal in the folder `examples`.
3. Start the first program of the book:

   ```text
   $ go run ./F5/cmd/01-water
   H2O 18.015 g/mol
   ```

The first lines of each program say how to start it. The programs of Chapter 3 of F5 are in `F5/cmd/03-...`, and so on.

**Licences.** The programs have the licence in `LICENSE-CODE`. The rest has the licence in `LICENSE`, but not all of the data: many of them are the work of other people. Each folder of `data` has a file `LICENSE.md` that says what you may do with it, and a file `CITATION.md` that says who measured it.

The books are free at <https://github.com/tamnd/chemistry3-handbook>. If a program does not run on your computer, please tell us there.
