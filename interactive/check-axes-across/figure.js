/* F7, chapter 2: xenon tetrafluoride and staggered ethane, with a line across the main axis to try half turns; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("check-axes-across", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8";
  var LIST = [
    { atoms: [["F", 1.9349, 0, 0], ["Xe", 0, 0, 0], ["F", 0, 0, 1.9349], ["F", -1.9349, 0, 0], ["F", 0, 0, -1.9349]],
    bonds: [[0, 1, 1], [1, 2, 1], [1, 3, 1], [1, 4, 1]] },
    { atoms: [["C", 0, 0.768, 0], ["C", 0, -0.768, 0], ["H", 0, 1.157, -1.019], ["H", 0.8825, 1.157, 0.5095], ["H", -0.8825, 1.157, 0.5095], ["H", 0.8825, -1.157, -0.5095], ["H", 0, -1.157, 1.019], ["H", -0.8825, -1.157, -0.5095]],
    bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1], [1, 5, 1], [1, 6, 1], [1, 7, 1]] }];
  var SIZE = [52, 62], MAIN = [4, 3];
  function line(a) { return [Math.cos(a * Math.PI / 180), 0, -Math.sin(a * Math.PI / 180)]; }

  function about(p, w, deg) {                                   // the turn of p about the direction w through the middle
    var a = deg * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), n = Math.hypot(w[0], w[1], w[2]), k = [w[0] / n, w[1] / n, w[2] / n];
    var d = (k[0] * p[0] + k[1] * p[1] + k[2] * p[2]) * (1 - c), x = [k[1] * p[2] - k[2] * p[1], k[2] * p[0] - k[0] * p[2], k[0] * p[1] - k[1] * p[0]];
    return [0, 1, 2].map(function (i) { return p[i] * c + x[i] * s + k[i] * d; });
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
  function wrong(old, f) {                                      // how many atoms come to a place where no atom of their kind was
    return old.filter(function (a) {
      var q = f(a.slice(1));
      return !old.some(function (b) { return b[0] === a[0] && Math.hypot(q[0] - b[1], q[1] - b[2], q[2] - b[3]) < 0.03; });
    }).length;
  }
  function model(f, old, bonds, o, t) {                         // the molecule after the move f, over rings at the old places
    var now = old.map(function (a) { return [a[0]].concat(f(a.slice(1))); }), out = S.molecule({ atoms: now, bonds: bonds }, o, t.f2);
    old.forEach(function (a) { out.push(ring(a.slice(1), a[0] === "H" ? 0.33 : 0.45, o, t, 'fill="none" stroke="#6B7280" stroke-width="1.5" stroke-dasharray="5 4"')); });
    return out;
  }
  function dot(p, o, t) {                                       // a red dot on the outside of one atom, to follow it
    var a = ring(p.map(function (x) { return x * (1 + 0.32 / Math.hypot(p[0], p[1], p[2])); }), 0.07, o, t, 'fill="#BE123C"');
    a.z += 0.5;
    return a;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var miss = wrong(LIST[v.pick - 1].atoms, function (p) { return about(p, line(v.at), v.by); });
      return { miss: miss, say: v.by === 0 ? "start" : v.by < 180 ? "way" : miss ? "wrong" : "move" };
    },
    draw: function (v, m, t) {
      var i = v.pick - 1, o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: SIZE[i] }, one = LIST[i], w = line(v.at);
      function f(p) { return about(p, w, v.by); }
      var pieces = model(f, one.atoms, one.bonds, o, t).concat(axis([0, 1, 0], 110 / SIZE[i], MAIN[i], o, t, false, "#94A3B8"), axis(w, 130 / SIZE[i], 2, o, t, false, BLUE));
      pieces.push(dot(f(one.atoms[one.atoms.length - 1].slice(1)), o, t));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
