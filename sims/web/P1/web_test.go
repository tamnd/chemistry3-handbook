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
	sim := "shells"
	add := func(fn string, args []float64, w []float64) {
		calls, want = append(calls, call{sim, fn, args}), append(want, w)
	}
	many := func(x []float64, err error) []float64 {
		t.Helper()
		if err != nil {
			t.Fatal(err)
		}
		return x
	}
	for _, x := range [][2]int{{1, 1}, {3, 2}, {11, 11}, {11, 10}, {17, 17}, {26, 26}} {
		z, k := float64(x[0]), float64(x[1])
		add("rooms", []float64{z, k}, many(shellsRooms(x[0], x[1])))
		add("left", []float64{z, k, 0, 500, 101}, many(shellsLeft(x[0], x[1], 0, 500, 101)))
		add("cloud", []float64{z, k, 0, 500, 101}, many(shellsCloud(x[0], x[1], 0, 500, 101)))
	}
	add("left", []float64{11, 11, 3, 300, 7}, many(shellsLeft(11, 11, 3, 300, 7)))
	// Null: no proton, too many protons, no electron, more electrons than protons, half an electron, an orbital that is
	// not there, one place, too many places, and an end at 0.
	add("rooms", []float64{0, 0}, nil)
	add("rooms", []float64{37, 37}, nil)
	add("rooms", []float64{11, 0}, nil)
	add("rooms", []float64{11, 12}, nil)
	add("rooms", []float64{11, 10.5}, nil)
	add("left", []float64{11, 10, 3, 500, 101}, nil)
	add("left", []float64{11, 10, 2, 500, 1}, nil)
	add("cloud", []float64{11, 10, 2, 500, 2001}, nil)
	add("cloud", []float64{11, 10, 2, 0, 101}, nil)

	sim = "stickyBalls"
	for _, x := range [][3]float64{{300, 0.5, 1}, {150, 0.3, 2}, {800, 1, 3}} {
		add("box", x[:], many(stickyBox(x[0], x[1], int(x[2]))))
		add("pairs", []float64{x[1], 150, 800, 14}, many(stickyPairs(x[1], 150, 800, 14)))
	}
	// Null: too cold, no room, half a seed, one place, too many places, and a range that runs backward.
	add("box", []float64{10, 0.5, 1}, nil)
	add("box", []float64{300, 0.001, 1}, nil)
	add("box", []float64{300, 0.5, 1.5}, nil)
	add("pairs", []float64{0.5, 150, 800, 1}, nil)
	add("pairs", []float64{0.5, 150, 800, 201}, nil)
	add("pairs", []float64{0.5, 800, 150, 14}, nil)
	return calls, want
}

// The numbers of sodium in the page: four orbitals, the whole nucleus in the middle, and one proton left far away.
func TestSodium(t *testing.T) {
	r, err := shellsRooms(11, 11)
	if err != nil {
		t.Fatal(err)
	}
	if len(r) != 24 || r[18] != 3 || r[19] != 0 || r[20] != 1 {
		t.Fatalf("the orbitals are %v", r)
	}
	q, err := shellsLeft(11, 11, 2, 2000, 3)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(q[0]-11) > 1e-9 || math.Abs(q[2]-1) > 1e-6 {
		t.Errorf("the charge that is left goes from %g to %g, want 11 to 1", q[0], q[2])
	}
}

// The numbers of argon in the page: at 300 K the pulls win, at 700 K the pushes, and the short game agrees with the sum
// over pairs in a wide box.
func TestArgon(t *testing.T) {
	for _, x := range []struct{ kelvin, sign float64 }{{300, -1}, {700, 1}} {
		b, err := stickyBox(x.kelvin, 1, 1)
		if err != nil {
			t.Fatal(err)
		}
		if len(b) != 3+3*stickyAtoms {
			t.Fatalf("%d numbers", len(b))
		}
		p, err := stickyPairs(1, x.kelvin, 1000, 2)
		if err != nil {
			t.Fatal(err)
		}
		if z := 1 + b[0] - b[1]; (z-1)*x.sign <= 0 || math.Abs(z-p[0]) > 0.02 {
			t.Errorf("at %g K the box has %g and the pairs give %g", x.kelvin, z, p[0])
		}
	}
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
    return r === null ? null : Array.from(r);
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
	bundle := filepath.Join(dir, "P1.wasm")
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
	t.Logf("P1.wasm: %d bytes, %d gzipped", len(raw), z.Len())
	// fmt and encoding/json would make the bundle about 3.4 MB; without them it is under 2.5 MB.
	if len(raw) > 2_500_000 {
		t.Errorf("P1.wasm has %d bytes, want at most 2.5 MB", len(raw))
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
	if res.Vol != "P1" || len(res.Out) != len(calls) {
		t.Fatalf("node gave volume %q and %d results, want P1 and %d", res.Vol, len(res.Out), len(calls))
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
