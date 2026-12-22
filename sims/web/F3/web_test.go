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

	spread "github.com/tamnd/chemistry3-handbook/sims/F3/spread-of-s/model"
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
	add := func(fn string, args []float64, w []float64) {
		calls, want = append(calls, call{"spreadOfS", fn, args}), append(want, w)
	}
	many := func(x []float64, err error) []float64 {
		t.Helper()
		if err != nil {
			t.Fatal(err)
		}
		return x
	}
	for _, n := range []int{2, 3, 10, 50} {
		add("samples", []float64{float64(n), 30, 1908}, many(spreadSamples(n, 30, 1908)))
		add("law", []float64{float64(n), 3, 61}, many(spreadLaw(n, 3, 61)))
		add("below", []float64{float64(n), 0.5}, []float64{spread.Law{N: n}.Below(0.5)})
	}
	// Null: one reading, too many readings, no sample, too many samples, half a sample, one place, a law that ends at
	// 0, and a standard deviation below 0.
	add("samples", []float64{1, 30, 1}, nil)
	add("samples", []float64{101, 30, 1}, nil)
	add("samples", []float64{3, 0, 1}, nil)
	add("samples", []float64{3, 2001, 1}, nil)
	add("samples", []float64{3, 2.5, 1}, nil)
	add("law", []float64{3, 3, 1}, nil)
	add("law", []float64{3, 0, 61}, nil)
	add("below", []float64{3, -1}, nil)
	return calls, want
}

// The numbers of one sample: s and the mean belong to the readings that follow them.
func TestSamplesHoldTheirReadings(t *testing.T) {
	x, err := spreadSamples(3, 5, 1908)
	if err != nil {
		t.Fatal(err)
	}
	if len(x) != 25 {
		t.Fatalf("%d numbers, want 25", len(x))
	}
	for i := 0; i < len(x); i += 5 {
		s, m, r := x[i], x[i+1], x[i+2:i+5]
		mean := (r[0] + r[1] + r[2]) / 3
		sum := 0.0
		for _, v := range r {
			sum += (v - mean) * (v - mean)
		}
		if math.Abs(m-mean) > 1e-12 || math.Abs(s-math.Sqrt(sum/2)) > 1e-12 {
			t.Errorf("sample %d: s %g and mean %g do not belong to %v", i/5, s, m, r)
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
	bundle := filepath.Join(dir, "F3.wasm")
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
	t.Logf("F3.wasm: %d bytes, %d gzipped", len(raw), z.Len())
	// fmt and encoding/json would make the bundle about 3.4 MB; without them it is under 2.5 MB.
	if len(raw) > 2_500_000 {
		t.Errorf("F3.wasm has %d bytes, want at most 2.5 MB", len(raw))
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
	if res.Vol != "F3" || len(res.Out) != len(calls) {
		t.Fatalf("node gave volume %q and %d results, want F3 and %d", res.Vol, len(res.Out), len(calls))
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
