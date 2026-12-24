/* F7, chapter 10: the three patterns of the hydrogen atoms of ammonia after one of the six moves; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("three-from-three", (function () {
  var S = chbSpace, W = 400, H = 290;
  var PLACES = [[0, 0, 0], [0, -0.38, 0.94], [0.8141, -0.38, -0.47], [-0.8141, -0.38, -0.47]], PATTERN = [[1, 1, 1], [2, -1, -1], [0, 1, -1]];
  function moved(p, d) {                                        // 0 to 2 turns by a third, or the mirror through the place d - 2
    var w = d > 2 ? PLACES[d - 2] : null;
    return d < 3 ? spin(p, 120 * d) : flip(p, [w[2], 0, -w[0]]);
  }
  function values(v) {                                          // the numbers on the three places after the move
    var out = [0, 0, 0];
    PATTERN[v.pattern - 1].forEach(function (x, i) {
      var q = moved(PLACES[i + 1], v.do);
      [1, 2, 3].forEach(function (j) { if (Math.hypot(q[0] - PLACES[j][0], q[2] - PLACES[j][2]) < 0.1) out[j - 1] = x; });
    });
    return out;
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
  function spin(p, deg) {                                       // a turn about the upright axis, against the clock from the top
    var a = deg * Math.PI / 180, c = Math.cos(a), s = Math.sin(a);
    return [p[0] * c + p[2] * s, p[1], p[2] * c - p[0] * s];
  }
  function flip(p, w) {                                         // the mirror picture of p in the plane that stands on the direction w
    var n = w[0] * w[0] + w[1] * w[1] + w[2] * w[2], d = 2 * (w[0] * p[0] + w[1] * p[1] + w[2] * p[2]) / n;
    return [0, 1, 2].map(function (i) { return p[i] - d * w[i]; });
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
  function word(p, text, o, t, dx, dy) {
    var a = S.place(p, o);
    return { z: a.z + 0.6, svg: '<text class="lab" x="' + t.f2(a.x + dx) + '" y="' + t.f2(a.y + dy) + '" text-anchor="middle">' + text + "</text>" };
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
      var a = PATTERN[v.pattern - 1], b = values(v), s = 0, n = 0;
      a.forEach(function (x, i) { s += x * b[i]; n += x * x; });
      return { one: b[0], two: b[1], three: b[2], keep: s / n, say: v.do === 0 ? "none" : s === n ? "same" : s === -n ? "opposite" : "mix" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 74 }, pieces;
      function f(p) { return moved(p, v.do); }
      pieces = frame(PLACES, f, o, t).concat([1, 2, 3].map(function (k) { var p = PLACES[k]; return word([1.78 * p[0], p[1], 1.78 * p[2]], k, o, t, 0, 4); }));
      PATTERN[v.pattern - 1].forEach(function (x, i) { if (x) pieces.push(puff(f(PLACES[i + 1]), 0.33 * Math.sqrt(Math.abs(x)), x > 0 ? 1 : -1, o, t)); });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
