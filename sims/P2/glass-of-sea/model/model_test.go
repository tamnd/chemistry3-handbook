package model

import (
	"encoding/csv"
	"math"
	"math/rand/v2"
	"os"
	"strconv"
	"testing"
)

func sea(t *testing.T, celsius, salinity float64) Constants {
	t.Helper()
	k, err := Sea(celsius, salinity)
	if err != nil {
		t.Fatal(err)
	}
	return k
}

func both(a, c float64) Known { return Known{Alkalinity: &a, Carbon: &c} }

// The guide prints these values for 25 °C and salinity 35, so that a program can be tested.
func TestGuide(t *testing.T) {
	k := sea(t, 25, 35)
	for _, x := range []struct {
		name      string
		got, want float64
		last      float64 // one unit of the last digit
	}{
		{"ln K0", math.Log(k.K0), -3.5617, 1e-4},
		{"log K1", math.Log10(k.K1), -5.8472, 1e-4},
		{"log K2", math.Log10(k.K2), -8.9660, 1e-4},
		{"ln KB", math.Log(k.KB), -19.7964, 1e-4},
		{"ln KW", math.Log(k.KW), -30.434, 1e-3},
	} {
		if math.Abs(x.got-x.want) > 0.51*x.last {
			t.Errorf("%s = %.5f, the guide has %g", x.name, x.got, x.want)
		}
	}
}

// The record of Hawaii has the carbon and the alkalinity of 339 cruises, and the pH, the carbonate, the pressure and aragonite that
// its keepers computed from them. On 244 cruises the pH was also measured with a dye.
func TestHawaii(t *testing.T) {
	file, err := os.Open("../../../../data/P2/hot-carbon/extract/surface.csv")
	if err != nil {
		t.Fatal(err)
	}
	defer file.Close()
	rows, err := csv.NewReader(file).ReadAll()
	if err != nil {
		t.Fatal(err)
	}
	place := map[string]int{}
	for i, name := range rows[0] {
		place[name] = i
	}
	var ph, carbonate, pressure, omega, dye, spread, n float64
	for _, row := range rows[1:] {
		get := func(name string) float64 {
			x, err := strconv.ParseFloat(row[place[name]], 64)
			if err != nil {
				t.Fatal(err)
			}
			return x
		}
		w, err := sea(t, get("temperature_c"), get("salinity")).Solve(both(get("alkalinity")*1e-6, get("total_carbon")*1e-6))
		if err != nil {
			t.Fatal(err)
		}
		ph = max(ph, math.Abs(w.PH-get("ph")))
		carbonate = max(carbonate, math.Abs(w.CO3*1e6/get("carbonate")-1))
		pressure = max(pressure, math.Abs(w.Pressure*1e6/get("pco2_uatm")-1))
		omega = max(omega, math.Abs(w.Omega/get("omega_aragonite")-1))
		if m := get("ph_measured"); !math.IsNaN(m) {
			n++
			dye += w.PH - m
			spread += (w.PH - m) * (w.PH - m)
		}
	}
	t.Logf("%d cruises: the largest differences are %.4f in pH, %.2f %% in carbonate, %.2f %% in pressure and %.2f %% in aragonite; against the dye %.0f values, mean %.4f, spread %.4f",
		len(rows)-1, ph, 100*carbonate, 100*pressure, 100*omega, n, dye/n, math.Sqrt(spread/n))
	if len(rows) != 340 || n != 244 {
		t.Errorf("%d cruises with %.0f measured pH", len(rows)-1, n)
	}
	if ph > 0.02 || carbonate > 0.02 || pressure > 0.02 || omega > 0.02 {
		t.Error("too far from the record")
	}
	if math.Abs(dye/n) > 0.005 {
		t.Error("too far from the dye")
	}
}

// Any two of the four numbers give the other two back.
func TestPairs(t *testing.T) {
	r := rand.New(rand.NewPCG(1965, 13))
	for range 400 {
		k := sea(t, 2+33*r.Float64(), 19+24*r.Float64())
		a, c := 1e-3+2e-3*r.Float64(), 1e-3+2e-3*r.Float64()
		w, err := k.Solve(both(a, c))
		if err != nil {
			t.Fatal(err)
		}
		if math.Abs(w.Alkalinity/a-1) > 1e-11 || math.Abs(w.Carbon/c-1) > 1e-11 {
			t.Fatalf("alkalinity %g and carbon %g come back as %g and %g", a, c, w.Alkalinity, w.Carbon)
		}
		for _, m := range []Known{{Alkalinity: &a, PH: &w.PH}, {Alkalinity: &a, Pressure: &w.Pressure}, {Carbon: &c, PH: &w.PH}, {Carbon: &c, Pressure: &w.Pressure}, {PH: &w.PH, Pressure: &w.Pressure}} {
			v, err := k.Solve(m)
			if err != nil {
				t.Fatal(err)
			}
			if math.Abs(v.PH-w.PH) > 1e-8 || math.Abs(v.CO3/w.CO3-1) > 1e-7 || math.Abs(v.Carbon/c-1) > 1e-7 || math.Abs(v.Alkalinity/a-1) > 1e-7 {
				t.Fatalf("%+v is not %+v", v, w)
			}
		}
	}
}

// The text: gas makes the pH fall, a shell that dissolves makes it rise, and the constants of pure water are wrong by 1.5 units.
func TestText(t *testing.T) {
	k := sea(t, 25.75, 35)
	solve := func(k Constants, a, c float64) Water {
		w, err := k.Solve(both(a*1e-6, c*1e-6))
		if err != nil {
			t.Fatal(err)
		}
		return w
	}
	w := solve(k, 2304.7, 2002.2)
	for _, x := range []struct {
		name      string
		got, want float64
		error     float64
	}{{"pH", w.PH, 8.038, 6e-4}, {"HCO3-", w.HCO3 * 1e6, 1776, 0.6}, {"CO3--", w.CO3 * 1e6, 215, 0.6}, {"CO2", w.CO2 * 1e6, 11, 0.6}, {"boron", k.Boron * 1e6, 415.8, 0.06}, {"borate", w.Borate * 1e6, 91, 0.6}} {
		if math.Abs(x.got-x.want) > x.error {
			t.Errorf("%s: %.4f, the text has %g", x.name, x.got, x.want)
		}
	}
	gas, shell := solve(k, 2304.7, 2052.2), solve(k, 2404.7, 2052.2)
	if !(gas.PH < w.PH && shell.PH > w.PH && gas.CO3 < w.CO3 && shell.CO3 > w.CO3) {
		t.Errorf("pH %.3f, with gas %.3f, with a dissolved shell %.3f", w.PH, gas.PH, shell.PH)
	}
	no := k
	no.Boron = 0
	if x := solve(no, 2304.7, 2002.2); math.Abs(x.CO3/w.CO3-1.39) > 0.006 {
		t.Errorf("without borate the carbonate is %.3f times as much, the text has 1.39", x.CO3/w.CO3)
	}
	p, err := Pure(25)
	if err != nil {
		t.Fatal(err)
	}
	if x := solve(p, 2304.7, 2002.2); math.Abs(x.PH-w.PH-1.5) > 0.1 {
		t.Errorf("with the constants of pure water the pH is %.3f, and %.3f with those of the sea", x.PH, w.PH)
	}
}

func TestErrors(t *testing.T) {
	for _, x := range [][2]float64{{1, 35}, {36, 35}, {25, 18}, {25, 44}, {math.NaN(), 35}} {
		if _, err := Sea(x[0], x[1]); err == nil {
			t.Errorf("%v: no error", x)
		}
	}
	if _, err := Pure(-1); err == nil {
		t.Error("pure water at -1 °C: no error")
	}
	k := sea(t, 25, 35)
	a, zero, ph, high, much, nan := 2.3e-3, 0.0, 8.0, 15.0, 1.0, math.NaN()
	for _, m := range []Known{{}, {Alkalinity: &a}, {Alkalinity: &a, Carbon: &a, PH: &ph}, {Alkalinity: &a, Carbon: &zero}, {Alkalinity: &a, PH: &high}, {Alkalinity: &zero, PH: &ph}, {Alkalinity: &nan, Carbon: &a},
		{Carbon: &a, Pressure: &much}, {PH: &ph, Pressure: &zero}} {
		if w, err := k.Solve(m); err == nil {
			t.Errorf("%+v: no error but %+v", m, w)
		}
	}
}
