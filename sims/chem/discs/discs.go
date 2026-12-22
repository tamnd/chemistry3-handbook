// Package discs is a crowd of hard discs in a flat box. sims/P2/collide lets them react, and sims/P1/gas-box counts their
// hits on the walls.
//
// The motion is event-driven, as in sims/M1/collide of Physics 3.0: the discs move in straight lines to the next contact
// of a pair, and the pair bounces like smooth elastic balls. There is no time step. A box of New wraps around, so it has no
// walls, and a box of NewWalls has four smooth walls. A queue holds the next events and a grid of cells limits the search,
// so the work for one collision does not grow with the number of discs.
//
// The units are nm, ps and u (1/1000 kg/mol), and then 1 u nm^2/ps^2 is 1 kJ/mol for one mole of discs.
//
// A crowd of hard discs is chaotic: a change of the last digit of one number gives another path after some collisions.
// Go may join x*y + z into one step on some processors, and it does not do so when the product is written float64(x*y).
// So each product here is written in that way, and the path uses only + - * / and the square root. Then a seed gives the
// same path on each machine and in the page.
package discs

import (
	"errors"
	"math"
	"math/rand/v2"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

// R is the gas constant in kJ/(mol K).
const R = 8.31446261815324e-3

var errArgs = errors.New("bad arguments")

// Box is a crowd of N equal discs.
type Box struct {
	N      int
	L      float64 // side of the box along x, nm
	H      float64 // side of the box along y, nm
	Walls  bool    // four walls, or a box that wraps around
	Radius float64 // nm
	Mass   float64 // u
	T      float64 // the temperature in K that the energy of the crowd belongs to
	Now    float64 // ps

	x, y, vx, vy []float64
	at           []float64 // the time of x and y of each disc
	turn         []uint32  // counts the collisions of a disc, so that old events in the queue can be known

	nx, ny int // the grid has nx x ny cells
	wx, wy float64
	cx, cy []int
	in     [][]int32 // the discs of each cell
	queue  []event
}

// event is a contact of i and j at the time t, or, with j < 0, the step of i into the next cell or its hit on a wall.
type event struct {
	t      float64
	i, j   int32
	ti, tj uint32
}

// The steps to the four next cells, as j of an event.
const (
	toRight = -1 - iota
	toLeft
	toTop
	toBottom
)

// The walls, as J of a Hit.
const (
	Right = -5 - iota
	Left
	Top
	Bottom
)

// New puts n discs at random places of a square box that wraps around, so that they do not overlap. All start with the same
// speed in random directions, the total momentum is zero, and the kinetic energy is that of a gas at the temperature T,
// (n - 1) R T for a mole of such boxes: the collisions make the distribution of the speeds. Call Warm before you measure.
func New(n int, side, radius, mass, T float64, seed, run uint64) (*Box, error) {
	if !(side >= 6.01*radius) {
		return nil, errArgs
	}
	cells := min(int(side/(2*radius)), max(3, int(math.Sqrt(float64(n)))))
	b := &Box{N: n, L: side, H: side, Radius: radius, Mass: mass, T: T, nx: cells, ny: cells}
	return b, b.start(seed, run)
}

// NewWalls puts n discs in a box with walls, of the length l along x and the height h along y. The walls take up momentum
// and no energy, so the total momentum is not kept, and the kinetic energy is n R T for a mole of such boxes.
func NewWalls(n int, l, h, radius, mass, T float64, seed, run uint64) (*Box, error) {
	if !(l >= 4*radius && h >= 4*radius) {
		return nil, errArgs
	}
	grid := func(side, other float64) int {
		return max(1, min(int(side/(2*radius)), int(math.Sqrt(float64(n)*side/other))))
	}
	b := &Box{N: n, L: l, H: h, Walls: true, Radius: radius, Mass: mass, T: T, nx: grid(l, h), ny: grid(h, l)}
	return b, b.start(seed, run)
}

func (b *Box) start(seed, run uint64) error {
	n, r := b.N, b.Radius
	if n < 2 || !(r > 0 && b.Mass > 0 && b.T > 0) || math.IsInf(b.L+b.H+r+b.Mass+b.T, 0) {
		return errArgs
	}
	if float64(n)*math.Pi*r*r/(b.L*b.H) > 0.4 {
		return errors.New("the box is too full")
	}
	b.wx, b.wy = b.L/float64(b.nx), b.H/float64(b.ny)
	b.in = make([][]int32, b.nx*b.ny)
	b.turn, b.at = make([]uint32, n), make([]float64, n)
	rng := stat.Rand(seed, run)
	for tries := 0; len(b.x) < n; tries++ {
		if tries > 10000*n {
			return errors.New("no room for the discs")
		}
		var x, y float64
		if b.Walls {
			x, y = r+float64((b.L-2*r)*rng.Float64()), r+float64((b.H-2*r)*rng.Float64())
		} else {
			x, y = float64(b.L*rng.Float64()), float64(b.H*rng.Float64())
		}
		cx, cy := min(int(x/b.wx), b.nx-1), min(int(y/b.wy), b.ny-1)
		if b.free(x, y, cx, cy) {
			i := len(b.x)
			b.x, b.y, b.cx, b.cy = append(b.x, x), append(b.y, y), append(b.cx, cx), append(b.cy, cy)
			b.in[cy*b.nx+cx] = append(b.in[cy*b.nx+cx], int32(i))
		}
	}
	b.aim(rng)
	for i := range n {
		b.predict(i, 0, 0)
	}
	return nil
}

// Cover is the part of the area of a square box under the discs.
func Cover(n int, side, radius float64) float64 {
	return float64(n) * math.Pi * radius * radius / (side * side)
}

func (b *Box) free(x, y float64, cx, cy int) bool {
	for dy := -1; dy <= 1; dy++ {
		for dx := -1; dx <= 1; dx++ {
			c, sx, sy := b.cell(cx+dx, cy+dy)
			if c < 0 {
				continue
			}
			for _, j := range b.in[c] {
				rx, ry := b.x[j]+sx-x, b.y[j]+sy-y
				if float64(rx*rx)+float64(ry*ry) < float64(4*b.Radius*b.Radius) {
					return false
				}
			}
		}
	}
	return true
}

// cell gives the number of a cell and the shift of its discs when the cell is on the other side of the box, or -1 for a cell
// behind a wall.
func (b *Box) cell(cx, cy int) (c int, sx, sy float64) {
	if b.Walls && (cx < 0 || cx >= b.nx || cy < 0 || cy >= b.ny) {
		return -1, 0, 0
	}
	if cx < 0 {
		cx, sx = cx+b.nx, -b.L
	} else if cx >= b.nx {
		cx, sx = cx-b.nx, b.L
	}
	if cy < 0 {
		cy, sy = cy+b.ny, -b.H
	} else if cy >= b.ny {
		cy, sy = cy-b.ny, b.H
	}
	return cy*b.nx + cx, sx, sy
}

func (b *Box) aim(rng *rand.Rand) {
	var mx, my float64
	for range b.N {
		for {
			u, v := float64(2*rng.Float64())-1, float64(2*rng.Float64())-1
			if s := float64(u*u) + float64(v*v); s > 0.01 && s <= 1 {
				s = math.Sqrt(s)
				b.vx, b.vy = append(b.vx, u/s), append(b.vy, v/s)
				break
			}
		}
		mx += b.vx[len(b.vx)-1]
		my += b.vy[len(b.vy)-1]
	}
	if b.Walls {
		mx, my = 0, 0
	}
	sum := 0.0
	for i := range b.vx {
		b.vx[i] -= mx / float64(b.N)
		b.vy[i] -= my / float64(b.N)
		sum += float64(b.vx[i]*b.vx[i]) + float64(b.vy[i]*b.vy[i])
	}
	scale := math.Sqrt(float64(2*b.want()) / float64(b.Mass*sum))
	for i := range b.vx {
		b.vx[i] = float64(b.vx[i] * scale)
		b.vy[i] = float64(b.vy[i] * scale)
	}
}

// want is the kinetic energy of the crowd in kJ/mol: R T/2 for each free direction. There are 2n of them in a box with
// walls, and 2n - 2 when the total momentum stays zero.
func (b *Box) want() float64 {
	n := b.N - 1
	if b.Walls {
		n = b.N
	}
	return float64(float64(n) * float64(R*b.T))
}

// Energy is the kinetic energy of all the discs now, in kJ/mol, and Momentum is their total momentum, in u nm/ps.
func (b *Box) Energy() float64 {
	sum := 0.0
	for i := range b.vx {
		sum += float64(b.vx[i]*b.vx[i]) + float64(b.vy[i]*b.vy[i])
	}
	return sum * b.Mass / 2
}

func (b *Box) Momentum() (px, py float64) {
	for i := range b.vx {
		px += float64(b.Mass * b.vx[i])
		py += float64(b.Mass * b.vy[i])
	}
	return px, py
}

// Speeds gives the speed of each disc in nm/ps.
func (b *Box) Speeds() []float64 {
	out := make([]float64, b.N)
	for i := range out {
		out[i] = math.Sqrt(float64(b.vx[i]*b.vx[i]) + float64(b.vy[i]*b.vy[i]))
	}
	return out
}

// Velocity gives the velocity of disc i now, in nm/ps.
func (b *Box) Velocity(i int) (vx, vy float64) { return b.vx[i], b.vy[i] }

// Place gives the place of disc i now, from 0 to L and from 0 to H.
func (b *Box) Place(i int) (x, y float64) {
	d := b.Now - b.at[i]
	x, y = b.x[i]+float64(b.vx[i]*d), b.y[i]+float64(b.vy[i]*d)
	if b.Walls {
		return x, y
	}
	return wrap(x, b.L), wrap(y, b.H)
}

func wrap(x, side float64) float64 {
	if x < 0 {
		return x + side
	}
	if x >= side {
		return x - side
	}
	return x
}

// Closest is the least distance between the centres of two discs now. It looks at each pair.
func (b *Box) Closest() float64 {
	least := math.Inf(1)
	for i := range b.N {
		xi, yi := b.Place(i)
		for j := range i {
			xj, yj := b.Place(j)
			dx, dy := math.Abs(xi-xj), math.Abs(yi-yj)
			if !b.Walls {
				dx, dy = math.Min(dx, b.L-dx), math.Min(dy, b.H-dy)
			}
			least = math.Min(least, math.Hypot(dx, dy))
		}
	}
	return least
}

// move brings disc i to the time now.
func (b *Box) move(i int, now float64) {
	d := now - b.at[i]
	b.x[i] += float64(b.vx[i] * d)
	b.y[i] += float64(b.vy[i] * d)
	b.at[i] = now
}

// contact is the time until i and j touch, from r and v, the place and the velocity of j seen from i, or +Inf.
func (b *Box) contact(rx, ry, vx, vy float64) float64 {
	rv := float64(rx*vx) + float64(ry*vy)
	if rv >= 0 {
		return math.Inf(1)
	}
	vv := float64(vx*vx) + float64(vy*vy)
	gap := float64(rx*rx) + float64(ry*ry) - float64(4*b.Radius*b.Radius)
	if gap <= 0 {
		return 0
	}
	d := float64(rv*rv) - float64(vv*gap)
	if d <= 0 {
		return math.Inf(1)
	}
	return gap / (math.Sqrt(d) - rv)
}

// predict puts the next events of disc i in the queue. After a step into a new cell, (dx, dy) is that step, and only the
// three cells in front are new; after a collision it is (0, 0), and all nine cells count.
func (b *Box) predict(i, dx, dy int) {
	x, y, vx, vy, now := b.x[i], b.y[i], b.vx[i], b.vy[i], b.at[i]
	for sy := -1; sy <= 1; sy++ {
		for sx := -1; sx <= 1; sx++ {
			if (dx != 0 && sx != dx) || (dy != 0 && sy != dy) {
				continue
			}
			c, ox, oy := b.cell(b.cx[i]+sx, b.cy[i]+sy)
			if c < 0 {
				continue
			}
			for _, k := range b.in[c] {
				j := int(k)
				if j == i {
					continue
				}
				d := now - b.at[j]
				t := b.contact(b.x[j]+float64(b.vx[j]*d)+ox-x, b.y[j]+float64(b.vy[j]*d)+oy-y, b.vx[j]-vx, b.vy[j]-vy)
				if !math.IsInf(t, 1) {
					b.push(event{now + t, int32(i), k, b.turn[i], b.turn[j]})
				}
			}
		}
	}
	t, to := math.Inf(1), int32(0)
	try := func(d float64, way int32) {
		if d = math.Max(0, d); d < t {
			t, to = d, way
		}
	}
	if vx > 0 {
		if b.Walls && b.cx[i] == b.nx-1 {
			try((b.L-b.Radius-x)/vx, Right)
		} else {
			try((float64(float64(b.cx[i]+1)*b.wx)-x)/vx, toRight)
		}
	} else if vx < 0 {
		if b.Walls && b.cx[i] == 0 {
			try((b.Radius-x)/vx, Left)
		} else {
			try((float64(float64(b.cx[i])*b.wx)-x)/vx, toLeft)
		}
	}
	if vy > 0 {
		if b.Walls && b.cy[i] == b.ny-1 {
			try((b.H-b.Radius-y)/vy, Top)
		} else {
			try((float64(float64(b.cy[i]+1)*b.wy)-y)/vy, toTop)
		}
	} else if vy < 0 {
		if b.Walls && b.cy[i] == 0 {
			try((b.Radius-y)/vy, Bottom)
		} else {
			try((float64(float64(b.cy[i])*b.wy)-y)/vy, toBottom)
		}
	}
	if to != 0 {
		b.push(event{now + t, int32(i), to, b.turn[i], 0})
	}
}

// Hit is a collision of two discs, or of disc I with a wall when J is Right, Left, Top or Bottom. Energy is the energy along
// the line of centres of two discs, m v^2/4 for the speed v at which they come together, in kJ/mol. Push is the momentum
// that a wall gets, 2 m v for the speed v at right angles to the wall, in u nm/ps.
type Hit struct {
	I, J   int
	Energy float64
	Push   float64
}

// Next runs to the next collision, with a disc or with a wall, and makes it. When there is none up to the time end, the box
// stops at end and ok is false.
func (b *Box) Next(end float64) (h Hit, ok bool) {
	for {
		if len(b.queue) == 0 || b.queue[0].t > end {
			b.Now = math.Max(b.Now, end)
			return Hit{}, false
		}
		e := b.pop()
		i := int(e.i)
		if e.ti != b.turn[i] || (e.j >= 0 && e.tj != b.turn[e.j]) {
			continue // one of them met another disc before
		}
		b.Now = math.Max(b.Now, e.t)
		b.move(i, b.Now)
		if e.j <= Right {
			push := b.wall(i, int(e.j))
			b.turn[i]++
			b.predict(i, 0, 0)
			return Hit{I: i, J: int(e.j), Push: push}, true
		}
		if e.j < 0 {
			b.step(i, int(e.j))
			continue
		}
		j := int(e.j)
		b.move(j, b.Now)
		energy := b.bounce(i, j)
		b.turn[i]++
		b.turn[j]++
		b.predict(i, 0, 0)
		b.predict(j, 0, 0)
		return Hit{I: i, J: j, Energy: energy}, true
	}
}

// bounce changes the velocities: equal discs exchange the parts of their velocities along the line of centres.
func (b *Box) bounce(i, j int) float64 {
	rx, ry := b.x[j]-b.x[i], b.y[j]-b.y[i]
	if !b.Walls {
		rx, ry = near(rx, b.L), near(ry, b.H)
	}
	r := math.Sqrt(float64(rx*rx) + float64(ry*ry))
	rx, ry = rx/r, ry/r
	v := float64(rx*(b.vx[j]-b.vx[i])) + float64(ry*(b.vy[j]-b.vy[i]))
	b.vx[i] += float64(v * rx)
	b.vy[i] += float64(v * ry)
	b.vx[j] -= float64(v * rx)
	b.vy[j] -= float64(v * ry)
	return b.Mass * float64(v*v) / 4
}

// wall turns disc i back at a smooth wall and gives the momentum that the wall gets.
func (b *Box) wall(i, at int) float64 {
	v := &b.vx[i]
	switch at {
	case Right:
		b.x[i] = b.L - b.Radius
	case Left:
		b.x[i] = b.Radius
	case Top:
		b.y[i], v = b.H-b.Radius, &b.vy[i]
	case Bottom:
		b.y[i], v = b.Radius, &b.vy[i]
	}
	*v = -*v
	return float64(2 * b.Mass * math.Abs(*v))
}

func near(d, side float64) float64 {
	if d > side/2 {
		return d - side
	}
	if d < -side/2 {
		return d + side
	}
	return d
}

// step moves disc i into the next cell.
func (b *Box) step(i, way int) {
	old := b.cy[i]*b.nx + b.cx[i]
	list := b.in[old]
	for k, d := range list {
		if int(d) == i {
			list[k] = list[len(list)-1]
			b.in[old] = list[:len(list)-1]
			break
		}
	}
	dx, dy := 0, 0
	switch way {
	case toRight:
		dx = 1
		b.cx[i]++
		b.x[i] = float64(float64(b.cx[i]) * b.wx)
		if b.cx[i] == b.nx {
			b.cx[i], b.x[i] = 0, 0
		}
	case toLeft:
		dx = -1
		b.x[i] = float64(float64(b.cx[i]) * b.wx)
		b.cx[i]--
		if b.cx[i] < 0 {
			b.cx[i], b.x[i] = b.nx-1, b.L
		}
	case toTop:
		dy = 1
		b.cy[i]++
		b.y[i] = float64(float64(b.cy[i]) * b.wy)
		if b.cy[i] == b.ny {
			b.cy[i], b.y[i] = 0, 0
		}
	case toBottom:
		dy = -1
		b.y[i] = float64(float64(b.cy[i]) * b.wy)
		b.cy[i]--
		if b.cy[i] < 0 {
			b.cy[i], b.y[i] = b.ny-1, b.H
		}
	}
	c := b.cy[i]*b.nx + b.cx[i]
	b.in[c] = append(b.in[c], int32(i))
	b.predict(i, dx, dy)
}

// Warm makes a number of collisions with other discs for each disc, so that the crowd forgets its start, and then sets the
// clock to 0.
func (b *Box) Warm(each int) {
	for k := 0; k < each*b.N/2; { // one collision has two discs
		h, ok := b.Next(math.Inf(1))
		if !ok {
			break
		}
		if h.J >= 0 {
			k++
		}
	}
	for i := range b.at {
		b.at[i] -= b.Now
	}
	for k := range b.queue {
		b.queue[k].t -= b.Now
	}
	b.Now = 0
}

// push and pop keep the queue as a heap with the first event at the front. Two events at the same time are in the order of
// their discs, so that the path does not depend on the history of the heap.
func (e event) before(f event) bool {
	if e.t != f.t {
		return e.t < f.t
	}
	if e.i != f.i {
		return e.i < f.i
	}
	return e.j < f.j
}

func (b *Box) push(e event) {
	q := append(b.queue, e)
	k := len(q) - 1
	for k > 0 {
		up := (k - 1) / 2
		if !e.before(q[up]) {
			break
		}
		q[k] = q[up]
		k = up
	}
	q[k] = e
	b.queue = q
}

func (b *Box) pop() event {
	q := b.queue
	first, last := q[0], q[len(q)-1]
	q = q[:len(q)-1]
	b.queue = q
	k := 0
	for {
		c := 2*k + 1
		if c >= len(q) {
			break
		}
		if c+1 < len(q) && q[c+1].before(q[c]) {
			c++
		}
		if !q[c].before(last) {
			break
		}
		q[k] = q[c]
		k = c
	}
	if len(q) > 0 {
		q[k] = last
	}
	return first
}
