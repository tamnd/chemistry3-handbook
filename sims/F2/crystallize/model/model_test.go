package model

import (
	"encoding/csv"
	"math"
	"math/rand/v2"
	"os"
	"strconv"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: %.6g, want %.6g", what, got, want)
	}
}

// acid is the benzoic acid of Section 7.3 of F2: 2.00 g in 50 g of water, cooled in ice, with 3 g of liquor in the crystals.
func acid() Plan {
	return Plan{Curve: Curves["benzoic"], Mass: 2, Water: 50, Hot: 100, Film: 3, Holds: 100, Wash: 10}
}

// The examples of the chapter.
func TestChapter(t *testing.T) {
	for _, k := range []struct {
		solid                         string
		mass, water, hot, cold, comes float64
	}{
		{"sugar", 260.4, 100, 50, 20, 56.5}, // ex:cry-sugar-and-salt
		{"salt", 36.67, 100, 50, 20, 0.85},
		{"sugar", 100, 40, 50, 20, 18.44}, // the smaller glass
		{"sugar", 100, 50, 50, 20, 0},     // and 10 g of water more
		{"benzoic", 2, 50, 100, 0, 1.915}, // ex:cry-benzoic
		{"benzoic", 2, 100, 100, 0, 1.83},
		{"benzoic", 2, 200, 100, 0, 1.66},
		{"sugar", 287.3, 100, 60, 20, 83.4}, // chk:cry-curve
		{"salt", 30, 100, 50, 20, 0},
		{"benzoic", 1.5, 60, 100, 0, 1.398}, // chk:cry-clean
		{"benzoic", 1.5, 60, 100, 20, 1.326},
	} {
		p := Plan{Curve: Curves[k.solid], Mass: k.mass, Water: k.water, Hot: k.hot, Cold: k.cold, Holds: 100}
		pr, _, err := p.Round(k.mass, 0)
		if err != nil {
			t.Fatal(err)
		}
		near(t, k.solid, pr.Crystals, k.comes, 1e-9)
	}

	p := acid()
	p.Dirt = 0.1
	_, di, _ := p.Round(1.9, 0.1)
	near(t, "ex:cry-dirt-left", di.Film, 0.006, 1e-12)

	p = acid()
	p.Washes = 1
	pr, di, _ := p.Round(2, 0)
	near(t, "ex:cry-cold-wash, product", pr.Washings, 0.017, 1e-12)
	p.Washes = 2
	p.Dirt = 0.1
	_, di, _ = p.Round(1.9, 0.1)
	near(t, "ex:cry-cold-wash, dirt after two", di.Film, 0.006*9/169, 1e-12)

	// chk:cry-clean, the last one: the dirt is as hard to dissolve as the acid.
	p = Plan{Curve: Curves["benzoic"], Mass: 2.2, Water: 50, Hot: 100, Holds: 0.17}
	_, di, _ = p.Round(2, 0.2)
	near(t, "0.20 g of dirt", di.Crystals, 0.2-0.085*1, 1e-12)
	p.Mass = 2.05
	_, di, _ = p.Round(2, 0.05)
	near(t, "0.05 g of dirt", di.Crystals, 0, 0)
}

// In 2000 random rounds the crystals, the film, the liquor and the washing water add up to the start, and none is negative.
func TestBooks(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 1))
	for range 2000 {
		p := acid()
		p.Dirt = 0.5 * r.Float64()
		p.Water = 35 + 1000*math.Pow(r.Float64(), 4)
		p.Cold = 60 * r.Float64()
		p.Film = 10 * r.Float64()
		p.Holds = r.Float64()
		p.Fits = 2 * r.Float64()
		p.Washes = r.IntN(6)
		p.Wash = 40 * r.Float64()
		pr, di, err := p.Round(2-p.Dirt, p.Dirt)
		if err != nil {
			t.Fatal(err)
		}
		near(t, "product", pr.Sum(), 2-p.Dirt, 1e-12)
		near(t, "dirt", di.Sum(), p.Dirt, 1e-12)
		for _, x := range []float64{pr.Crystals, pr.Film, pr.Liquor, pr.Washings, di.Crystals, di.Film, di.Liquor, di.Washings} {
			if x < 0 {
				t.Fatalf("%+v: %+v %+v", p, pr, di)
			}
		}
	}
}

// The dirt that fits is shared out in the ratio Fits. With Fits 1 the crystals are as dirty as the raw solid.
func TestFits(t *testing.T) {
	p := acid()
	p.Dirt, p.Film, p.Fits = 0.1, 0, 0.02
	pr, di, _ := p.Round(1.9, 0.1)
	near(t, "ratio", di.Crystals/pr.Crystals/(di.Liquor/pr.Liquor), 0.02, 1e-12)
	p.Fits = 1
	pr, di, _ = p.Round(1.9, 0.1)
	near(t, "Fits 1", di.Kept()/pr.Kept(), 0.1/1.9, 1e-12)
}

// When nothing is in the crystals, n rounds leave the share (film/water)^n of the dirt.
func TestRounds(t *testing.T) {
	p := acid()
	p.Dirt = 0.1
	_, dirt, err := p.Run(4)
	if err != nil {
		t.Fatal(err)
	}
	for n, d := range dirt {
		near(t, "dirt", d/(0.1*math.Pow(0.06, float64(n))), 1, 1e-9)
	}
}

func TestTooMuchSolid(t *testing.T) {
	p := acid()
	p.Water = 34
	if _, _, err := p.Round(2, 0); err == nil {
		t.Error("34 g of water take less than 2.00 g, and there is no error")
	}
	p.Water = 2000
	if _, _, err := p.Run(2); err == nil {
		t.Error("no crystal comes, and the second round gives no error")
	}
}

// The curves are the tables of data/F2/solubility-curves.
func TestCurves(t *testing.T) {
	const dir = "../../../../data/F2/solubility-curves/extract/"
	if _, err := os.Stat(dir); err != nil {
		t.Skip("the data folder is not here")
	}
	for solid, file := range map[string][2]string{
		"benzoic":   {"benzoic-acid.csv", "g_per_100g_water"},
		"salicylic": {"salicylic-acid.csv", "g_per_1000g_solution"},
		"salt":      {"sodium-chloride.csv", "andrae_g_per_100g_water"},
		"sugar":     {"sucrose.csv", "g_per_100g_water"},
	} {
		f, err := os.Open(dir + file[0])
		if err != nil {
			t.Fatal(err)
		}
		rows, err := csv.NewReader(f).ReadAll()
		f.Close()
		if err != nil {
			t.Fatal(err)
		}
		c := Curves[solid]
		if len(rows)-1 != len(c.T) || len(c.S) != len(c.T) {
			t.Fatalf("%s: %d rows in the file, %d and %d numbers here", solid, len(rows)-1, len(c.T), len(c.S))
		}
		col := -1
		for i, h := range rows[0] {
			if h == file[1] {
				col = i
			}
		}
		if col < 0 {
			t.Fatalf("%s has no column %s", file[0], file[1])
		}
		for i, row := range rows[1:] {
			temp, _ := strconv.ParseFloat(row[0], 64)
			s, _ := strconv.ParseFloat(row[col], 64)
			if solid == "salicylic" {
				s = 100 * s / (1000 - s)
			}
			near(t, solid+" temperature", c.T[i], temp, 0)
			near(t, solid, c.S[i], s, 1e-12)
			near(t, solid+" read", c.At(temp), s, 1e-12)
		}
	}
}
