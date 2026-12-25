/* F7, chapter 10: the six combinations of the p clouds of benzene; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("six-combinations", (function () {
  var S = chbSpace, W = 400, H = 290;
  var PATTERN = [[1, 1, 1, 1, 1, 1], [2, 1, -1, -2, -1, 1], [0, 1, 1, 0, -1, -1], [2, -1, -1, 2, -1, -1], [0, 1, -1, 0, 1, -1], [1, -1, 1, -1, 1, -1]], NAME = ["a<tspan dy='4' font-size='8'>2u</tspan>", "e<tspan dy='4' font-size='8'>1g</tspan>", "e<tspan dy='4' font-size='8'>1g</tspan>", "e<tspan dy='4' font-size='8'>2u</tspan>", "e<tspan dy='4' font-size='8'>2u</tspan>", "b<tspan dy='4' font-size='8'>2g</tspan>"];
  function at(deg, r) { return [r * Math.sin(deg * Math.PI / 180), 0, r * Math.cos(deg * Math.PI / 180)]; }
  function changes(a) {                                         // how often the sign changes on the way round; a zero does not count
    var b = a.filter(function (x) { return x !== 0; });
    return b.filter(function (x, i) { return x * b[(i + 1) % b.length] < 0; }).length;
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
      var a = PATTERN[v.pattern - 1], i = a[0] ? 0 : 1, x = (a[(i + 5) % 6] + a[i + 1]) / a[i], c = changes(a);
      return { x: x, changes: c, electrons: x > 0 ? 2 : 0, say: ["low", "two", "four", "top"][c / 2] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 70 }, a = PATTERN[v.pattern - 1], pieces = [title(NAME[v.pattern - 1])], big = Math.sqrt(a.reduce(function (s, x) { return s + x * x; }, 0));
      function line(deg) { pieces = pieces.concat(seg(at(deg, 1.75), at(deg + 180, 1.75), o, t, 'stroke="#6B7280" stroke-width="1.5"')); }
      a.forEach(function (x, i) {
        var p = at(60 * i, 1.2), s = x > 0 ? 1 : -1, c = ring(p, 0.05, o, t, 'fill="#1F2937" stroke="#fff" stroke-width="1"');
        c.z += 6;
        pieces = pieces.concat(seg(p, at(60 * i + 60, 1.2), o, t, 'stroke="#94A3B8" stroke-width="3"'), [c]);
        if (x) pieces.push(drop(p, [0, 1, 0], 0.15 + 1.55 * Math.abs(x) / big, s, 0.34, o, t), drop(p, [0, -1, 0], 0.15 + 1.55 * Math.abs(x) / big, -s, 0.34, o, t));
        if (i < 3 && x === 0) line(60 * i);
        if (i < 3 && x * a[i + 1] < 0) line(60 * i + 30);
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
