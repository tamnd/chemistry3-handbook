package main

import (
	"bytes"
	"compress/gzip"
	"encoding/json"
	"fmt"
	"math"
	"os"
	"os/exec"
	"path/filepath"
	"runtime"
	"strings"
	"testing"

	clock "github.com/tamnd/chemistry3-handbook/sims/P2/one-by-one/model"
)

// A call of the bundle: the simulation, the function and its arguments.
type call struct {
	Sim  string    `json:"sim"`
	Fn   string    `json:"fn"`
	Args []float64 `json:"args"`
}

// The calls of the gate, and the values of the native functions for them (nil where the bundle must give null).
func gate(t *testing.T) ([]call, [][]float64) {
	var calls []call
	var want [][]float64
	add := func(sim, fn string, args []float64, w []float64) {
		calls, want = append(calls, call{sim, fn, args}), append(want, w)
	}
	one := func(x float64, err error) []float64 {
		t.Helper()
		if err != nil {
			t.Fatal(err)
		}
		return []float64{x}
	}
	many := func(x []float64, err error) []float64 {
		t.Helper()
		if err != nil {
			t.Fatal(err)
		}
		return x
	}
	mix := []float64{clock.C0, clock.M0, clock.K0, clock.K1}
	c := clock.Clock{C0: clock.C0, M0: clock.M0, K0: clock.K0, K1: clock.K1}
	with := func(more ...float64) []float64 { return append(append([]float64(nil), mix...), more...) }
	add("oneByOne", "curve", with(300, 61), many(clockCurve(c, 300, 61)))
	add("oneByOne", "formula", mix[:3], []float64{clock.C0 / (clock.K0 * clock.M0 * clock.M0)})
	add("oneByOne", "switch", mix, one(c.Switch()))
	for run := range 5 {
		add("oneByOne", "box", with(20, 2019, float64(run), 300, 61), many(clockBox(c, 20, 2019, run, 300, 61)))
		add("oneByOne", "boxSwitch", with(20, 2019, float64(run)), one(c.RunSwitch(20, 2019, uint64(run))))
	}
	// Bad arguments give null: no vitamin C, one time, too many times, too many molecules, half a molecule, and a
	// constant that is not a number.
	add("oneByOne", "curve", []float64{0, 6, 1, 1, 300, 61}, nil)
	add("oneByOne", "curve", with(300, 1), nil)
	add("oneByOne", "curve", with(300, 5001), nil)
	add("oneByOne", "box", with(5001, 1, 1, 300, 61), nil)
	add("oneByOne", "boxSwitch", with(2.5, 1, 1), nil)
	add("oneByOne", "formula", []float64{1, 0, 1}, nil)
	for run := range 3 {
		add("collide", "frames", []float64{25, 25, 8, 400, 10, 1921, float64(run), 200, 101}, many(crowdFrames(25, 25, 8, 400, 10, 1921, run, 200, 101)))
	}
	add("collide", "frames", []float64{100, 200, 25, 600, 5, 1, 1, 300, 11}, many(crowdFrames(100, 200, 25, 600, 5, 1, 1, 300, 11)))
	add("collide", "k", []float64{50, 8, 400, 10}, one(crowdK(50, 8, 400, 10)))
	add("collide", "left", []float64{25, 30, 8, 0.02, 200, 101}, many(crowdLeft(25, 30, 8, 0.02, 200, 101)))
	// Null: too many discs, a box that is too full, half a disc, a temperature of 0, a barrier below 0, a time that is
	// too long, and a box with no side.
	add("collide", "frames", []float64{300, 300, 60, 400, 10, 1, 1, 200, 101}, nil)
	add("collide", "frames", []float64{250, 250, 8, 400, 10, 1, 1, 200, 101}, nil)
	add("collide", "frames", []float64{2.5, 25, 8, 400, 10, 1, 1, 200, 101}, nil)
	add("collide", "frames", []float64{25, 25, 8, 0, 10, 1, 1, 200, 101}, nil)
	add("collide", "frames", []float64{25, 25, 8, 400, -1, 1, 1, 200, 101}, nil)
	add("collide", "frames", []float64{25, 25, 8, 400, 10, 1, 1, 1e7, 101}, nil)
	add("collide", "k", []float64{50, 0, 400, 10}, nil)
	add("collide", "left", []float64{0, 25, 8, 0.02, 200, 101}, nil)
	for run := range 3 {
		add("twoBlocks", "trace", []float64{25, 25, 40, 10, 1877, float64(run), 2000}, many(blocksTrace(25, 25, 40, 10, 1877, run, 2000)))
		add("twoBlocks", "places", []float64{10, 40, 40, 10, 1877, float64(run), 2000}, many(blocksPlaces(10, 40, 40, 10, 1877, run, 2000)))
	}
	add("twoBlocks", "shares", []float64{25, 25, 50}, many(blocksShares(25, 25, 50)))
	// Null: a solid with no place, half a packet, too many packets, too many steps.
	add("twoBlocks", "trace", []float64{0, 25, 40, 10, 1877, 1, 100}, nil)
	add("twoBlocks", "trace", []float64{25, 25, 0.5, 10, 1877, 1, 100}, nil)
	add("twoBlocks", "places", []float64{25, 25, 40, 5001, 1877, 1, 100}, nil)
	add("twoBlocks", "places", []float64{25, 25, 40, 10, 1877, 1, 100001}, nil)
	add("twoBlocks", "shares", []float64{25, 0, 50}, nil)
	for which := range 2 {
		for _, acid := range []float64{0, 10, 23.9, 30} {
			add("blood", "state", []float64{24, 5.33, acid, float64(which)}, many(bloodState(24, 5.33, acid, which)))
		}
	}
	add("blood", "curve", []float64{8, 1.77, 30, 121}, many(bloodCurve(8, 1.77, 30, 121)))
	// Null: no base, acid below 0, a third vessel, one amount of acid.
	add("blood", "state", []float64{0, 5.33, 10, 0}, nil)
	add("blood", "state", []float64{24, 5.33, -1, 0}, nil)
	add("blood", "state", []float64{24, 5.33, 10, 2}, nil)
	add("blood", "curve", []float64{24, 5.33, 30, 1}, nil)
	for seed := range 3 {
		add("paintedIons", "trace", []float64{100, 300, 10, float64(seed), 60}, many(paintedTrace(100, 300, 10, seed, 60)))
		add("paintedIons", "places", []float64{100, 300, 10, float64(seed), 60}, many(paintedPlaces(100, 300, 10, seed, 60)))
	}
	add("paintedIons", "places", []float64{100, 200, 5, 1, 0}, many(paintedPlaces(100, 200, 5, 1, 0)))
	// Null: no layer, too many ions, more to swap than there are, time that goes back.
	add("paintedIons", "trace", []float64{100, 0, 10, 1, 60}, nil)
	add("paintedIons", "trace", []float64{100, 2001, 10, 1, 60}, nil)
	add("paintedIons", "places", []float64{100, 300, 101, 1, 60}, nil)
	add("paintedIons", "places", []float64{100, 300, 10, 1, -1}, nil)
	return calls, want
}

// differ says where got and want differ by more than 1e-12 of the size of want, or "".
func differ(got, want []float64) string {
	if len(got) != len(want) {
		return fmt.Sprintf("%d values, want %d", len(got), len(want))
	}
	for i := range want {
		if math.Abs(got[i]-want[i]) > 1e-12*math.Max(1, math.Abs(want[i])) {
			return fmt.Sprintf("value %d is %.17g, want %.17g", i, got[i], want[i])
		}
	}
	return ""
}

// The script that runs the bundle in Node: it loads wasm_exec.js of the Go that built it, reads the calls on stdin
// and writes the results as JSON when the bundle calls chbSimReady.
const driver = `
require(process.argv[2]);
const fs = require("fs");
const calls = JSON.parse(fs.readFileSync(0, "utf8"));
globalThis.chbSimReady = (vol) => {
  const out = calls.map((c) => {
    const r = chbSim[c.sim][c.fn](...c.args);
    return r === null ? null : typeof r === "number" ? [r] : Array.from(r);
  });
  fs.writeSync(1, JSON.stringify({ vol, out }));
  process.exit(0);
};
const go = new Go();
WebAssembly.instantiate(fs.readFileSync(process.argv[3]), go.importObject).then((r) => go.run(r.instance));
`

// The gate of the bundle: built for js/wasm as the site builds it, and run in Node, it gives the values of the
// models run natively, to 1e-12. The test needs node on PATH; it is skipped without node and with -short.
func TestBundleInNode(t *testing.T) {
	if testing.Short() {
		t.Skip("-short: the bundle is not built")
	}
	node, err := exec.LookPath("node")
	if err != nil {
		t.Skip("no node on PATH")
	}
	gocmd, err := exec.LookPath("go")
	if err != nil {
		gocmd = filepath.Join(runtime.GOROOT(), "bin", "go")
	}
	root, err := exec.Command(gocmd, "env", "GOROOT").Output()
	if err != nil {
		t.Fatal(err)
	}
	wasmExec := filepath.Join(strings.TrimSpace(string(root)), "lib", "wasm", "wasm_exec.js")
	if _, err := os.Stat(wasmExec); err != nil {
		t.Fatalf("no wasm_exec.js: %v", err)
	}
	dir := t.TempDir()
	bundle := filepath.Join(dir, "P2.wasm")
	build := exec.Command(gocmd, "build", "-trimpath", "-ldflags=-s -w", "-o", bundle, ".")
	build.Env = append(os.Environ(), "GOOS=js", "GOARCH=wasm")
	if out, err := build.CombinedOutput(); err != nil {
		t.Fatalf("go build for js/wasm: %v\n%s", err, out)
	}
	raw, err := os.ReadFile(bundle)
	if err != nil {
		t.Fatal(err)
	}
	var z bytes.Buffer
	zw, _ := gzip.NewWriterLevel(&z, gzip.BestCompression)
	zw.Write(raw)
	zw.Close()
	t.Logf("P2.wasm: %d bytes, %d gzipped", len(raw), z.Len())
	// fmt and encoding/json would make the bundle about 3.4 MB; without them it is under 2.5 MB.
	if len(raw) > 2_500_000 {
		t.Errorf("P2.wasm has %d bytes, want at most 2.5 MB", len(raw))
	}

	script := filepath.Join(dir, "driver.js")
	if err := os.WriteFile(script, []byte(driver), 0o644); err != nil {
		t.Fatal(err)
	}
	calls, want := gate(t)
	in, _ := json.Marshal(calls)
	run := exec.Command(node, script, wasmExec, bundle)
	run.Stdin = bytes.NewReader(in)
	var stderr bytes.Buffer
	run.Stderr = &stderr
	out, err := run.Output()
	if err != nil {
		t.Fatalf("node: %v\n%s", err, stderr.String())
	}
	var res struct {
		Vol string      `json:"vol"`
		Out [][]float64 `json:"out"`
	}
	if err := json.Unmarshal(out, &res); err != nil {
		t.Fatalf("the output of node: %v\n%.300s", err, out)
	}
	if res.Vol != "P2" || len(res.Out) != len(calls) {
		t.Fatalf("node gave volume %q and %d results, want P2 and %d", res.Vol, len(res.Out), len(calls))
	}
	for i, c := range calls {
		if want[i] == nil {
			if res.Out[i] != nil {
				t.Errorf("call %d %s.%s%v: %d values, want null", i, c.Sim, c.Fn, c.Args, len(res.Out[i]))
			}
			continue
		}
		if d := differ(res.Out[i], want[i]); d != "" {
			t.Errorf("call %d %s.%s%v in Node: %s", i, c.Sim, c.Fn, c.Args, d)
		}
	}
}
