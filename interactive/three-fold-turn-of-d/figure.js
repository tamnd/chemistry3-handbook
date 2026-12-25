/* F7, chapter 11: one of the five d orbitals, turned about a corner of the cube; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("three-fold-turn-of-d", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8";
  var NAME = ["<tspan font-style='italic'>xy</tspan>", "<tspan font-style='italic'>xz</tspan>", "<tspan font-style='italic'>yz</tspan>", "<tspan font-style='italic'>x² − y²</tspan>", "<tspan font-style='italic'>z²</tspan>"];
  function inner(j, k, f) {                                     // how much of the orbital j is in the turned orbital k; the twelve corners of an icosahedron are enough
    var g = (1 + Math.sqrt(5)) / 2, sum = 0, n = 0;
    [0, 1, 2].forEach(function (i) {
      [[1, g], [1, -g], [-1, g], [-1, -g]].forEach(function (s) {
        var p = [0, 0, 0];
        p[i] = s[0];
        p[(i + 1) % 3] = s[1];
        sum += value(j, f(p)) * value(k, p);
        n += value(k, p) * value(k, p);
      });
    });
    return Math.round(1e9 * sum / n) / 1e9 + 0;
  }
  function verdict(v, f, step) {
    if (v.go === 0) return "start";
    if (v.go % step) return "way";
    var all = [1, 2, 3, 4, 5].map(function (j) { return inner(j, v.shape, f); }), hit = all.findIndex(function (x) { return Math.abs(x) > 0.999; });
    if (hit < 0) return "mix";
    return hit !== v.shape - 1 ? "other" : all[hit] > 0 ? "same" : "opposite";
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
  function word(p, text, o, t, dx, dy) {
    var a = S.place(p, o);
    return { z: a.z + 0.6, svg: '<text class="lab" x="' + t.f2(a.x + dx) + '" y="' + t.f2(a.y + dy) + '" text-anchor="middle">' + text + "</text>" };
  }
  function title(text) { return { z: 99, svg: '<text class="lab" x="14" y="24" style="font-size:15px">' + text + "</text>" }; }
  function letters(r, o, t) {                                   // the names of the axes at their plus ends
    return [["x", [0, 0, r]], ["y", [r, 0, 0]], ["z", [0, r, 0]]].map(function (a) { var w = word(a[1], "<tspan font-style='italic'>" + a[0] + "</tspan>", o, t, a[0] === "x" ? 9 : 0, a[0] === "x" ? 11 : 4); w.z = 90; return w; });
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
  function about(p, w, deg) {                                   // the turn of p about the direction w through the middle
    var a = deg * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), n = Math.hypot(w[0], w[1], w[2]), k = [w[0] / n, w[1] / n, w[2] / n];
    var d = (k[0] * p[0] + k[1] * p[1] + k[2] * p[2]) * (1 - c), x = [k[1] * p[2] - k[2] * p[1], k[2] * p[0] - k[0] * p[2], k[0] * p[1] - k[1] * p[0]];
    return [0, 1, 2].map(function (i) { return p[i] * c + x[i] * s + k[i] * d; });
  }
  function box(f, look, o, t) {                                 // the edges of a cube with its corners at the distance 1, after the move f
    var out = [], h = 1 / Math.sqrt(3), i, a, b;
    for (i = 0; i < 12; i++) {
      a = [0, 0, 0];
      a[(i % 3 + 1) % 3] = i < 6 ? h : -h;
      a[(i % 3 + 2) % 3] = Math.floor(i / 3) % 2 ? h : -h;
      b = a.slice();
      a[i % 3] = h;
      b[i % 3] = -h;
      out = out.concat(seg(f(a), f(b), o, t, look));
    }
    return out;
  }
  function value(k, p) {                                        // the d orbital k in the direction p, with 1 at the end of a long lobe of z²
    var x = p[2], y = p[0], z = p[1], w = Math.sqrt(3), n = x * x + y * y + z * z;
    return [w * x * y, w * x * z, w * y * z, w / 2 * (x * x - y * y), (2 * z * z - x * x - y * y) / 2][k - 1] / n;
  }
  var LEAF = [[[1, 0, 1], [-1, 0, 1]], [[0, 1, 1], [0, -1, 1]], [[1, 1, 0], [1, -1, 0]], [[0, 0, 1], [1, 0, 0]], [[0, 1, 0]]];
  function hull(a) {                                            // the outline of a crowd of points
    var c = function (o, p, q) { return (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0]); };
    function half(list) {
      var out = [];
      list.forEach(function (p) {
        while (out.length > 1 && c(out[out.length - 2], out[out.length - 1], p) <= 0) out.pop();
        out.push(p);
      });
      return out.slice(0, -1);
    }
    a.sort(function (p, q) { return p[0] - q[0] || p[1] - q[1]; });
    return half(a).concat(half(a.slice().reverse()));
  }
  function dcloud(k, f, length, o, t) {                         // four leaves, or two leaves and a ring, after the move f
    var out = [], pts = [], i, j, b, c, r = 0.13 * length;
    LEAF[k - 1].forEach(function (w, n) {
      [1, -1].forEach(function (e) { out.push(drop([0, 0, 0], f(w.map(function (x) { return e * x; })), length, n ? -1 : 1, 0.27, o, t)); });
    });
    if (k === 5) {
      for (i = 0; i < 24; i++) {
        b = i * Math.PI / 12;
        c = S.place(f([0.42 * length * Math.cos(b), 0, 0.42 * length * Math.sin(b)]), o);
        for (j = 0; j < 12; j++) pts.push([c.x + r * o.scale * Math.cos(j * Math.PI / 6), c.y + r * o.scale * Math.sin(j * Math.PI / 6)]);
      }
      out.push({ z: -0.02, svg: '<path d="M' + hull(pts).map(function (q) { return t.f2(q[0]) + " " + t.f2(q[1]); }).join("L") + 'Z" ' + skin(-1) + "/>" });
    }
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      function f(p) { return about(p, [1, 1, 1], v.go); }
      return { keep: inner(v.shape, v.shape, f), say: { start: "start", way: "way", same: "home", other: "next", mix: "mix" }[verdict(v, f, 120)] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 88 }, pieces;
      function f(p) { return about(p, [1, 1, 1], v.go); }
      pieces = box(function (p) { return p; }, 'stroke="#94A3B8" stroke-width="1.4"', o, t).concat(axis([1, 1, 1], 1.18, 3, o, t, false, BLUE), dcloud(v.shape, f, 0.85, o, t), letters(1.2, o, t), [title(NAME[v.shape - 1])]);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
