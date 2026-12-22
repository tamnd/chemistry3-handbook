# Simulations

The simulations of Chemistry 3.0 are Go programs in this module, `github.com/tamnd/chemistry3-handbook/sims` (docs/plan/42-figures-and-code.md and 45-architecture.md). Each one is in `sims/<code>/<name>/` and has:

- `main.go`, a command that writes the data for the figures of the PDF (CSV and JSON) into an output folder;
- the model and the integrator, in the same package, or in `sims/<code>/<name>/model/` when a moving figure of the site runs it (below);
- a test file that checks the program against a known result: a conserved quantity (mass, charge, energy) to a stated tolerance, an exact solution, or a published number;
- a short `README.md`: what the program models, how to run it, what it writes and what the tests check.

The code uses the standard library and, when a program needs it, gonum. Run the checks from the root of the handbook:

```sh
cd sims
gofmt -l .
go vet ./...
go test ./...
```

`scripts/ci.sh` runs the same steps. A chapter names a simulation in a `simulation` block with `sim=<name>` (docs/content-format.md), and `chb check` (K003) checks that `sims/<code>/<name>/` has `main.go`, a test and a `README.md`. A figure program reads the output with `ph.read_table(path)` of the drawing kit of chb (docs/figures.md). Commit the output that a figure reads, and run the command again when the program changes, because the cache of the figures does not follow the data files.

When a simulation is merged, it gets a row in a table here with its chapter, its method and what its tests check. The first simulations come with the sample chapter of P2: `P2/vitamin-c-clock`, `P2/one-by-one` and `P2/arrhenius-1921`.

## WebAssembly

A moving figure of the site can run a simulation in the page (docs/plan/42-figures-and-code.md). The model of that simulation is a package of its own, `sims/<code>/<name>/model/`, with the tests of the model, and `main.go` is a thin command over it. `sims/web/<code>/` is the bundle of a volume: a command for GOOS=js GOARCH=wasm that puts one object for each simulation on `globalThis.chbSim`, with no fmt and no encoding/json. Its test builds the bundle as the site builds it, runs it in Node and checks each function against the model run natively, to 1e-12; the test is skipped with no `node` on PATH. The bundles are build output: chb builds them for the site, and git does not keep `*.wasm`.

A moving figure names its bundle with `sim: <code>` in its `figure.yaml`, and `chb check` runs the checks of the figure on the bundle in Node (docs/figures.md of chemistry3-agent).
