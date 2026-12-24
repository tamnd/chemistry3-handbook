/* F7, chapter 10: the six p clouds of benzene after one move of each of the twelve kinds; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("six-atoms-under-moves", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8", GREEN = "#0D9488";
  var MOVE = [
    [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
    [[0.5, 0, 0.8660254], [0, 1, 0], [-0.8660254, 0, 0.5]],
    [[-0.5, 0, 0.8660254], [0, 1, 0], [-0.8660254, 0, -0.5]],
    [[-1, 0, 0], [0, 1, 0], [0, 0, -1]],
    [[-1, 0, 0], [0, -1, 0], [0, 0, 1]],
    [[-0.5, 0, 0.8660254], [0, -1, 0], [0.8660254, 0, 0.5]],
    [[-1, 0, 0], [0, -1, 0], [0, 0, -1]],
    [[-0.5, 0, 0.8660254], [0, -1, 0], [-0.8660254, 0, -0.5]],
    [[0.5, 0, 0.8660254], [0, -1, 0], [-0.8660254, 0, 0.5]],
    [[1, 0, 0], [0, -1, 0], [0, 0, 1]],
    [[-0.5, 0, 0.8660254], [0, 1, 0], [0.8660254, 0, 0.5]],
    [[-1, 0, 0], [0, 1, 0], [0, 0, 1]]];
  var AXIS = [[0, 1, 0], [0, 1, 0], [0, 1, 0], [0, 1, 0], [0, 0, 1], [0.5, 0, 0.866], [0, 1, 0], [0, 1, 0], [0, 1, 0], [0, 1, 0], [0.866, 0, -0.5], [1, 0, 0]],
    SIGN = [0, 6, 3, 2, 2, 2, 0, 3, 6, 0, 0, 0], OPEN = [0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0], PLANE = [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1];
  var NAME = ["<tspan font-style='italic'>E</tspan>", "<tspan font-style='italic'>C</tspan><tspan dy='4' font-size='11'>6</tspan>", "<tspan font-style='italic'>C</tspan><tspan dy='4' font-size='11'>3</tspan>", "<tspan font-style='italic'>C</tspan><tspan dy='4' font-size='11'>2</tspan>", "<tspan font-style='italic'>C</tspan><tspan dy='4' font-size='11'>2</tspan><tspan dy='-9' font-size='11'>′</tspan>", "<tspan font-style='italic'>C</tspan><tspan dy='4' font-size='11'>2</tspan><tspan dy='-9' font-size='11'>″</tspan>", "<tspan font-style='italic'>i</tspan>", "<tspan font-style='italic'>S</tspan><tspan dy='4' font-size='11'>3</tspan>", "<tspan font-style='italic'>S</tspan><tspan dy='4' font-size='11'>6</tspan>", "<tspan font-style='italic'>σ</tspan><tspan dy='4' font-size='11'>h</tspan>", "<tspan font-style='italic'>σ</tspan><tspan dy='4' font-size='11'>d</tspan>", "<tspan font-style='italic'>σ</tspan><tspan dy='4' font-size='11'>v</tspan>"];
  var RING = [0, 1, 2, 3, 4, 5].map(function (k) { return [Math.sin(k * Math.PI / 3), 0, Math.cos(k * Math.PI / 3)]; });
  function by(k) { return function (p) { return MOVE[k].map(function (r) { return r[0] * p[0] + r[1] * p[1] + r[2] * p[2]; }); }; }
  function stays(f, p) { var q = f(p); return Math.hypot(q[0] - p[0], q[1] - p[1], q[2] - p[2]) < 0.01; }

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
  function sign(p, n, o, t, open, colour) {                     // the sign at the end of an axis: filled for a turn, open for an improper turn
    var a = S.place(p, o), d = [], k, b;
    if (n === 2) d = [[0, -9], [4, -3], [4, 3], [0, 9], [-4, 3], [-4, -3]];
    for (k = 0; n > 2 && k < n; k++) {
      b = 2 * Math.PI * k / n - Math.PI / 2 + (n % 2 ? 0 : Math.PI / n);
      d.push([8 * Math.cos(b), 8 * Math.sin(b)]);
    }
    return { z: a.z, svg: '<path d="M' + d.map(function (q) { return t.f2(a.x + q[0]) + " " + t.f2(a.y + q[1]); }).join("L") + 'Z" stroke="' + colour + '" stroke-width="2" fill="' + (open ? "#fff" : colour) + '"/>' };
  }
  function axis(w, half, n, o, t, open, colour) {               // an axis through the middle with its sign at one end
    var k = half / Math.hypot(w[0], w[1], w[2]), a = w.map(function (x) { return k * x; }), b = a.map(function (x) { return -x; });
    return seg(b, a, o, t, 'stroke="' + colour + '" stroke-width="2"').concat([sign(a.map(function (x) { return x * (1 + 0.12 / half); }), n, o, t, open, colour)]);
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
      var f = by(v.kind - 1), n = RING.filter(function (p) { return stays(f, p); }).length, s = n * Math.round(f([0, 1, 0])[1]) + 0;
      return { stay: n, sum: s, say: v.kind === 1 ? "start" : n === 0 ? "none" : s > 0 ? "plus" : "minus" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 74 }, f = by(v.kind - 1), up = Math.round(f([0, 1, 0])[1]), pieces = [title(NAME[v.kind - 1])], w = AXIS[v.kind - 1], u, d, k = v.kind - 1;
      RING.forEach(function (p, i) {
        var q = f(p).map(function (x) { return 1.15 * x; }), n = RING[(i + 1) % 6].map(function (x) { return 1.15 * x; });
        pieces = pieces.concat(seg(p.map(function (x) { return 1.15 * x; }), n, o, t, 'stroke="#94A3B8" stroke-width="3"'));
        pieces.push(drop(q, [0, 1, 0], 0.72, up, 0.32, o, t), drop(q, [0, -1, 0], 0.72, -up, 0.32, o, t));
        if (stays(f, p)) { d = ring(q, 0.17, o, t, 'fill="none" stroke="#B45309" stroke-width="2.5"'); d.z += 6; pieces.push(d); }
        if (i === 0) { d = ring(q, 0.07, o, t, 'fill="#BE123C"'); d.z += 7; pieces.push(d); }
      });
      if (SIGN[k]) pieces = pieces.concat(axis(w, 1.6, SIGN[k], o, t, OPEN[k] === 1, OPEN[k] ? GREEN : BLUE));
      if (PLANE[k]) {
        u = w[1] ? [[1.6, 0, 0], [0, 0, 1.6]] : [[1.6 * w[2], 0, -1.6 * w[0]], [0, 1, 0]];
        pieces = pieces.concat(sheet(u[0], u[1], o, t));
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
