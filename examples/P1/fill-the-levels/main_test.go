package main

import (
	"slices"
	"strconv"
	"strings"
	"testing"
)

// A new row begins with each s subshell. The lengths are those of Section 7.4.
func TestRows(t *testing.T) {
	var rows []int
	for n := 1; n <= 118; n++ {
		if list := fill(n); strings.HasSuffix(list[len(list)-1], "s1") {
			rows = append(rows, 0)
		}
		rows[len(rows)-1]++
	}
	if want := []int{2, 8, 8, 18, 18, 32, 32}; !slices.Equal(rows, want) {
		t.Errorf("the rows are %v, want %v", rows, want)
	}
	for k, n := range rows { // the formula of the same section
		if l := (k+1)/2 + 1; n != 2*l*l {
			t.Errorf("row %d has %d elements, and the formula gives %d", k+1, n, 2*l*l)
		}
	}
}

func TestFill(t *testing.T) {
	for n, want := range map[int]string{
		11:  "1s2 2s2 2p6 3s1",
		34:  "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p4",
		120: "1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d10 5p6 6s2 4f14 5d10 6p6 7s2 5f14 6d10 7p6 8s2",
	} {
		if got := strings.Join(fill(n), " "); got != want {
			t.Errorf("%d electrons: %s, want %s", n, got, want)
		}
	}
	for n := 1; n <= last; n++ {
		sum := 0
		for _, r := range fill(n) {
			e, err := strconv.Atoi(r[2:])
			if err != nil {
				t.Fatal(err)
			}
			sum += e
		}
		if sum != n {
			t.Errorf("%d electrons go in, and %d sit there", n, sum)
		}
	}
}

func TestList(t *testing.T) {
	list := atoms()
	if len(list) != 108 {
		t.Fatalf("%d elements", len(list))
	}
	for i, a := range list { // no electron is lost in the typed list
		sum := 0
		for _, r := range a.subshells {
			e, err := strconv.Atoi(r[2:])
			if err != nil {
				t.Fatal(err)
			}
			sum += e
		}
		if sum != i+1 {
			t.Errorf("%s has %d electrons, want %d", a.symbol, sum, i+1)
		}
	}
	var off []string
	for _, z := range differ(list) {
		off = append(off, list[z-1].symbol)
	}
	// The 20 elements of the map in Section 7.5.
	if got, want := strings.Join(off, " "), "Cr Cu Nb Mo Ru Rh Pd Ag La Ce Gd Pt Au Ac Th Pa U Np Cm Lr"; got != want {
		t.Errorf("got  %s\nwant %s", got, want)
	}
}

func TestRun(t *testing.T) {
	var b strings.Builder
	if err := run(nil, &b); err != nil {
		t.Fatal(err)
	}
	if !strings.HasPrefix(b.String(), " 24 Cr  3d5 4s1       and not  3d4 4s2\n") || !strings.HasSuffix(b.String(), "\n20 of 108 elements\n") {
		t.Errorf("got\n%s", b.String())
	}
	for _, bad := range []string{"0", "-1", "121", "x", "1 2"} {
		if run(strings.Fields(bad), &b) == nil {
			t.Errorf("%q gives no error", bad)
		}
	}
}
