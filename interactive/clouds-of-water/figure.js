/* F7, chapter 10: the four filled outer orbitals of water, each after one of the four moves; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("clouds-of-water", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8";
  var PLACES = [[0, 0, 0], [0.76, -0.59, 0], [-0.76, -0.59, 0]], COST = [32.4, 18.7, 14.8, 12.6];
  var CLOUD = [
    [[[0, 0, 0], 0.62, 1], [[0.76, -0.59, 0], 0.3, 1], [[-0.76, -0.59, 0], 0.3, 1]],
    [[[0, 0, 0], [1, 0, 0], 0.95, 1, 0.33], [[0, 0, 0], [-1, 0, 0], 0.95, -1, 0.33], [[0.76, -0.59, 0], 0.36, 1], [[-0.76, -0.59, 0], 0.36, -1]],
    [[[0, 0, 0], [0, 1, 0], 1.2, 1, 0.38], [[0, 0, 0], [0, -1, 0], 0.62, -1, 0.38], [[0.76, -0.59, 0], 0.27, -1], [[-0.76, -0.59, 0], 0.27, -1]],
    [[[0, 0, 0], [0, 0, 1], 1.05, 1, 0.36], [[0, 0, 0], [0, 0, -1], 1.05, -1, 0.36]]];
  var NAME = ["2a<tspan dy='4' font-size='8'>1</tspan>", "1b<tspan dy='4' font-size='8'>2</tspan>", "3a<tspan dy='4' font-size='8'>1</tspan>", "1b<tspan dy='4' font-size='8'>1</tspan>"];
  function moved(p, d) { return [d === 1 || d === 3 ? -p[0] : p[0], p[1], d === 1 || d === 2 ? -p[2] : p[2]]; }      // the half turn, the plane of the molecule, the plane across
  function factor(k, d) {                                       // compare the first drop or ball of each sign with the old picture
    var a = CLOUD[k], c = a[a.length - 1], q, hit;
    if (c.length > 3) return moved(c[1], d)[2] === c[1][2] ? 1 : -1;
    q = moved(c[0], d);
    a.forEach(function (b) { if (b.length === 3 && Math.hypot(b[0][0] - q[0], b[0][1] - q[1], b[0][2] - q[2]) < 0.01) hit = b[2] * c[2]; });
    return hit;
  }

  function seg(p, q, o, t, look) {                              // a line in space in short pieces, so that a ball hides only what is behind it
    var out = [], k, n = 12, a, b;
    function at(s) { return S.place([0, 1, 2].map(function (i) { return p[i] + s * (q[i] - p[i]); }), o); }
    for (k = 0; k < n; k++) {
      a = at(k / n);
      b = at((k + 1) / n);
      out.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" ' + look + "/>" });
    }
    return out;
  }
  function ring(p, r, o, t, look) {                             // a circle that marks a place in space
    var a = S.place(p, o);
    return { z: a.z - 0.05, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r * o.scale * a.f) + '" ' + look + "/>" };
  }
  var FILL = { "1": "#1D4ED8", "-1": "#CBD5E1" }, EDGE = { "1": "#1E3A8A", "-1": "#64748B" }, MARK = { "1": "#FFFFFF", "-1": "#1F2937" };
  function skin(s) { return 'fill="' + FILL[s] + '" fill-opacity="0.86" stroke="' + EDGE[s] + '" stroke-width="1.2"'; }
  function mark(x, y, s, t) {                                   // a plus or a minus as lines
    return '<path d="M' + t.f2(x - 4.5) + " " + t.f2(y) + "L" + t.f2(x + 4.5) + " " + t.f2(y) + (s > 0 ? "M" + t.f2(x) + " " + t.f2(y - 4.5) + "L" + t.f2(x) + " " + t.f2(y + 4.5) : "") + '" stroke="' + MARK[s] + '" stroke-width="1.7" fill="none"/>';
  }
  function puff(p, r, s, o, t) {                                // a round cloud; its sign stands higher than the dot of the atom
    var a = S.place(p, o), k = r * o.scale * a.f;
    return { z: a.z, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(k) + '" ' + skin(s) + "/>" + (k > 9 ? mark(a.x, a.y - 0.5 * k, s, t) : "") };
  }
  function drop(base, way, length, s, wide, o, t) {             // one half of a p cloud: a drop that starts at the atom
    var n = Math.hypot(way[0], way[1], way[2]), r = wide * length, a = S.place(base, o), look = skin(s), svg;
    var b = S.place(base.map(function (x, i) { return x + (length - r) * way[i] / n; }), o), k = r * o.scale * b.f, x = b.x - a.x, y = b.y - a.y, d = Math.hypot(x, y);
    if (d <= 1.02 * k) svg = '<circle cx="' + t.f2(b.x) + '" cy="' + t.f2(b.y) + '" r="' + t.f2(k) + '" ' + look + "/>";
    else {
      var q = (d * d - k * k) / (d * d), h = k * Math.sqrt(d * d - k * k) / (d * d);
      svg = '<path d="M' + t.f2(a.x) + " " + t.f2(a.y) + "L" + t.f2(a.x + q * x - h * y) + " " + t.f2(a.y + q * y + h * x) + "A" + t.f2(k) + " " + t.f2(k) + " 0 1 0 " + t.f2(a.x + q * x + h * y) + " " + t.f2(a.y + q * y - h * x) + 'Z" stroke-linejoin="round" ' + look + "/>";
    }
    return { z: b.z, svg: svg + mark(b.x, b.y, s, t) };
  }
  function frame(places, f, o, t) {                             // sticks from the first atom to the others, and a dot on each atom
    var out = [], p = places.map(f);
    p.forEach(function (q, i) {
      var c = ring(q, 0.05, o, t, 'fill="#1F2937" stroke="#fff" stroke-width="1"');
      c.z += 6;
      out.push(c);
      if (i) out = out.concat(seg(p[0], q, o, t, 'stroke="#94A3B8" stroke-width="3"'));
    });
    return out;
  }
  function sheet(u, w, o, t) {                                  // a mirror through the middle: a square in small pieces that one can see through
    var out = [], i, j, m = 8;
    function at(a, b) { return S.place([0, 1, 2].map(function (k) { return (2 * a / m - 1) * u[k] + (2 * b / m - 1) * w[k]; }), o); }
    for (i = 0; i < m; i++) {
      for (j = 0; j < m; j++) {
        var c = [at(i, j), at(i + 1, j), at(i + 1, j + 1), at(i, j + 1)];
        out.push({ z: (c[0].z + c[2].z) / 2, svg: '<path fill="#B45309" fill-opacity="0.22" d="M' + c.map(function (q) { return t.f2(q.x) + " " + t.f2(q.y); }).join("L") + 'Z"/>' });
      }
    }
    return out;
  }
  function axis(w, half, n, o, t, open, colour) {               // an axis through the middle with its sign at one end
    var k = half / Math.hypot(w[0], w[1], w[2]), a = w.map(function (x) { return k * x; }), b = a.map(function (x) { return -x; });
    return seg(b, a, o, t, 'stroke="' + colour + '" stroke-width="2"').concat([sign(a.map(function (x) { return x * (1 + 0.12 / half); }), n, o, t, open, colour)]);
  }
  function sign(p, n, o, t, open, colour) {                     // the sign at the end of an axis: filled for a turn, open for an improper turn
    var a = S.place(p, o), d = [], k, b;
    if (n === 2) d = [[0, -9], [4, -3], [4, 3], [0, 9], [-4, 3], [-4, -3]];
    for (k = 0; n > 2 && k < n; k++) {
      b = 2 * Math.PI * k / n - Math.PI / 2 + (n % 2 ? 0 : Math.PI / n);
      d.push([8 * Math.cos(b), 8 * Math.sin(b)]);
    }
    return { z: a.z, svg: '<path d="M' + d.map(function (q) { return t.f2(a.x + q[0]) + " " + t.f2(a.y + q[1]); }).join("L") + 'Z" stroke="' + colour + '" stroke-width="2" fill="' + (open ? "#fff" : colour) + '"/>' };
  }
  function clouds(list, f, o, t) {                              // round clouds [place, size, sign] and drops [place, direction, length, sign, width], after the move f
    var zero = f([0, 0, 0]);
    return list.map(function (c) {
      if (c.length === 3) return puff(f(c[0]), c[1], c[2], o, t);
      return drop(f(c[0]), f(c[1]).map(function (x, i) { return x - zero[i]; }), c[2], c[3], c[4], o, t);
    });
  }
  function title(text) { return { z: 99, svg: '<text class="lab" x="14" y="24" style="font-size:15px">' + text + "</text>" }; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var s = factor(v.level - 1, v.do);
      return { cost: COST[v.level - 1], sign: s, say: v.do === 0 ? "none" : s > 0 ? "same" : "opposite" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 82 }, pieces;
      function f(p) { return moved(p, v.do); }
      pieces = frame(PLACES, f, o, t).concat(clouds(CLOUD[v.level - 1], f, o, t), [title(NAME[v.level - 1])]);
      if (v.do === 1) pieces = pieces.concat(axis([0, 1, 0], 1.35, 2, o, t, false, BLUE));
      if (v.do === 2) pieces = pieces.concat(sheet([1.15, 0, 0], [0, 1.25, 0], o, t));
      if (v.do === 3) pieces = pieces.concat(sheet([0, 0, 1.15], [0, 1.25, 0], o, t));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
