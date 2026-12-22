package model

import (
	"math"
	"math/big"
	"testing"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func ways(n, q int) *big.Int { return new(big.Int).Binomial(int64(q+n-1), int64(q)) }

// The shares are the exact quotients of the binomial coefficients, and they add up to 1.
func TestShares(t *testing.T) {
	for _, c := range [][3]int{{3, 3, 4}, {5, 5, 10}, {25, 25, 50}, {10, 40, 50}, {60, 200, 90}, {1, 1, 7}} {
		a, b, q := c[0], c[1], c[2]
		sum := 0.0
		for k, x := range Shares(a, b, q) {
			num := new(big.Int).Mul(ways(a, k), ways(b, q-k))
			want, _ := new(big.Rat).SetFrac(num, ways(a+b, q)).Float64()
			if math.Abs(x-want) > 1e-11 {
				t.Errorf("%v, k = %d: %.15g, want %.15g", c, k, x, want)
			}
			sum += x
		}
		if math.Abs(sum-1) > 1e-11 {
			t.Errorf("%v: the shares add up to %.15g", c, sum)
		}
	}
}

// The number of packets stays the same, no place has fewer than none, and QA is the sum of solid A.
func TestPackets(t *testing.T) {
	s, err := New(7, 13, 30, 5, 1865, 1)
	if err != nil {
		t.Fatal(err)
	}
	for step := range 20000 {
		s.Step()
		all, left := 0, 0
		for i, n := range s.N {
			if n < 0 {
				t.Fatalf("step %d: place %d has %d packets", step, i, n)
			}
			all += n
			if i < s.A {
				left += n
			}
		}
		if all != 35 || s.Q != 35 || left != s.QA {
			t.Fatalf("step %d: %d packets in all and %d in A, want 35 and %d", step, all, left, s.QA)
		}
	}
}

// With 5 + 5 places the share of the time at each split is its share of the arrangements, within four standard errors.
// The steps of one run depend on each other, so the error comes from 400 separate runs, all of which start with every
// packet in solid A.
func TestHistogram(t *testing.T) {
	const a, b, q, runs, first, steps = 5, 5, 10, 400, 2000, 5000
	sums := make([]stat.Sample, q+1)
	for r := range runs {
		s, err := New(a, b, q, 0, 1877, uint64(r))
		if err != nil {
			t.Fatal(err)
		}
		s.Run(first)
		count := make([]int, q+1)
		for range steps {
			s.Step()
			count[s.QA]++
		}
		for k, n := range count {
			sums[k].Add(float64(n) / steps)
		}
	}
	for k, want := range Shares(a, b, q) {
		got, e := sums[k].Mean(), sums[k].Err()
		t.Logf("%2d packets in A: %.5f +- %.5f, exact %.5f", k, got, e, want)
		if math.Abs(got-want) > 4*e {
			t.Errorf("%d packets in A: %.5f +- %.5f, want %.5f", k, got, e, want)
		}
	}
}

// In a small system (2 + 2 places, 3 packets) each of the 20 arrangements comes equally often, not only each split.
func TestEachArrangement(t *testing.T) {
	const runs = 40000
	count := map[[4]int]int{}
	for r := range runs {
		s, err := New(2, 2, 3, 0, 4, uint64(r))
		if err != nil {
			t.Fatal(err)
		}
		s.Run(120)
		count[[4]int(s.N)]++
	}
	if len(count) != 20 {
		t.Fatalf("%d arrangements, want 20", len(count))
	}
	chi2 := 0.0
	for _, n := range count {
		d := float64(n) - runs/20
		chi2 += d * d / (runs / 20)
	}
	t.Logf("chi^2 = %.1f for 19 degrees of freedom", chi2)
	if chi2 > 19+4*math.Sqrt(2*19) {
		t.Errorf("chi^2 = %.1f is too large for 19 degrees of freedom", chi2)
	}
}

func TestBadArguments(t *testing.T) {
	for _, c := range [][4]int{{0, 1, 1, 1}, {1, 0, 1, 1}, {1, 1, -1, 1}, {1, 1, 1, -1}} {
		if _, err := New(c[0], c[1], c[2], c[3], 1, 1); err == nil {
			t.Errorf("%v: no error", c)
		}
	}
}
