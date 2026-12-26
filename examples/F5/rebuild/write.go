package rebuild

import (
	"bytes"
	"errors"
	"fmt"
	"os"

	"github.com/tamnd/chemistry3-handbook/examples/F5/plot"
)

// region clear
// Made has the names of all files that this program makes. Each of them can be made again.
var Made = []string{"rates.csv", "rate.svg", "straight.svg", "whole.svg", "table.txt"}

// Clear deletes the files of Made in this folder, and no other file.
func Clear(folder string) error {
	if err := os.MkdirAll(folder, 0o755); err != nil {
		return err
	}
	for _, name := range Made {
		err := os.Remove(folder + "/" + name)
		if err != nil && !errors.Is(err, os.ErrNotExist) {
			return err
		}
	}
	return nil
}

// endregion

// Points writes rates.csv: a line for each run, with the way back to its reading.
func Points(rates []Rate) string {
	text := "run,line,start_uM,rate_uM_per_min,log_per_min\n"
	for _, r := range rates {
		text = text + fmt.Sprintf("%.0f,%d,%.2f,%.2f,%.3f\n", r.Name, r.Line, r.Start, r.Mean, r.Log)
	}
	return text
}

// Plots gives the three plots of the paper: the rate, the straight line, and the law of the whole run.
func Plots(rates []Rate) (a, b, c plot.Plot) {
	const rate, start = "mean rate in µmol/L per minute", "dye at the start in µmol/L"
	a = plot.Plot{XWords: start, YWords: rate, Left: 0, Right: 80, Bottom: 0, Top: 30}
	b = plot.Plot{XWords: start, YWords: "start divided by rate, in minutes", Left: 0, Right: 80, Bottom: 0, Top: 4}
	c = plot.Plot{XWords: "ln(start/left) divided by the time, per minute", YWords: rate, Left: 0, Right: 1, Bottom: 0, Top: 40}
	for _, r := range rates {
		a.X, a.Y = append(a.X, r.Start), append(a.Y, r.Mean)
		b.X, b.Y = append(b.X, r.Start), append(b.Y, r.Start/r.Mean)
		c.X, c.Y = append(c.X, r.Log), append(c.Y, r.Mean)
	}
	return a, b, c
}

// Constants writes table.txt: K_M and V in three ways, beside the numbers of the paper.
func Constants(runs []Run, rates []Rate, uK, uV float64) (string, error) {
	bent, err1 := Bent(rates)
	straight, err2 := Straight(rates)
	whole, err3 := Whole(runs)
	if err := errors.Join(err1, err2, err3); err != nil {
		return "", err
	}
	const enzyme = 0.0006 // µmol/L
	text := "K_M in umol/L, V in umol/L per minute, k_cat per second\n"
	row := func(name, sign string, value, u float64, digits int, paper string) {
		text = text + fmt.Sprintf("%-22s %-5s %6.*f +- %-5.*f  paper %s\n", name, sign, digits, value, digits, u, paper)
	}
	row("rate after 48.9 s", "K_M", bent.P[0], bent.U[0], 1, "49 +- 2.7")
	row("", "V", bent.P[1], bent.U[1], 1, "37 +- 1.3")
	row("law after 48.9 s", "K_M", straight.P[0], straight.U[0], 1, "29 +- 4")
	row("", "V", straight.P[1], straight.U[1], 1, "33 +- 1.3")
	row("law, whole runs", "K_M", whole.P[0], uK, 1, "31 +- 3")
	row("", "V", 60*whole.P[1], 60*uV, 1, "33.2 +- 1.4")
	row("", "k_cat", whole.P[1]/enzyme, uV/enzyme, 0, "920 +- 40")
	return text, nil
}

// region write
// Write writes the five files of Made into the folder.
func Write(folder string, rates []Rate, constants string) error {
	texts := []string{Points(rates)}
	a, b, c := Plots(rates)
	for _, p := range []plot.Plot{a, b, c} {
		var picture bytes.Buffer
		if err := plot.Write(&picture, p); err != nil {
			return err
		}
		texts = append(texts, picture.String())
	}
	texts = append(texts, constants)
	for i, name := range Made {
		if err := os.WriteFile(folder+"/"+name, []byte(texts[i]), 0o644); err != nil {
			return err
		}
	}
	return nil
}

// endregion
