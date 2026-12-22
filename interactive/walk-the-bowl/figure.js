/* F1, chapter 6: the sum of squares of five points over the height and the slope of a line, as a bowl to turn, with a walker on it;
   see figure.yaml. In space the height C goes along x, the sum up along y, and the slope B along -z. */
chbFigure("walk-the-bowl", (function () {
  var S = chbSpace, W = 420, H = 300, N = 12, SURF = "#4C7391", ONE = "#0F6868", TWO = "#5B3E8C";
  var X = [42, 56, 83, 111, 167], Y = [46, 72, 120, 161, 227], MEAN = 91.8;

  function sum(c, b) {
    var s = 0, i, d;
    for (i = 0; i < 5; i++) { d = Y[i] - c - b * (X[i] - MEAN); s += d * d; }
    return s;
  }
  function slopes(c, b) {
    var a = 0, e = 0, i, d;
    for (i = 0; i < 5; i++) { d = Y[i] - c - b * (X[i] - MEAN); a -= 2 * d; e -= 2 * d * (X[i] - MEAN); }
    return [a, e];
  }
  function mix(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + part + "%, var(--ink, #1a1a1a))"; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var g = slopes(v.c, v.b), one = Math.abs(g[0]) < 6, two = Math.abs(g[1]) < 250;
      return { sum: sum(v.c, v.b), one: g[0], two: g[1], say: one && two ? "bottom" : one || two ? "half" : "slope" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2 + 6, scale: 62 }, all = [], vi = t.lang === "vi", i, j;
      function at(c, b, z) { return S.place([(c - 125) / 7.5, 1.7 * z / 2500 - 0.85, -(b - 1.45) / 0.175], o, true); }
      function on(c, b) { return at(c, b, sum(c, b)); }
      function pts(q) { return q.map(function (r) { return t.f2(r.x) + "," + t.f2(r.y); }).join(" "); }
      for (i = 0; i < N; i++) {
        for (j = 0; j < N; j++) {
          var c0 = 110 + 30 * i / N, c1 = 110 + 30 * (i + 1) / N, b0 = 1.1 + 0.7 * j / N, b1 = 1.1 + 0.7 * (j + 1) / N;
          var q = [on(c0, b0), on(c1, b0), on(c1, b1), on(c0, b1)];
          all.push({ z: (q[0].z + q[1].z + q[2].z + q[3].z) / 4, svg: '<polygon points="' + pts(q) + '" fill="' + SURF + '" fill-opacity="0.22" stroke="' + SURF + '" stroke-width="0.6"/>' });
        }
      }
      function way(f, hex) {
        var p = [];
        for (i = 0; i <= 40; i++) p.push(f(i / 40));
        return '<polyline fill="none" stroke-width="2.4" style="' + mix("stroke", hex, 82) + '" points="' + pts(p) + '"/>';
      }
      var here = on(v.c, v.b), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      out += way(function (u) { return on(110 + 30 * u, v.b); }, ONE) + way(function (u) { return on(v.c, 1.1 + 0.7 * u); }, TWO);
      out += '<circle class="dot-a" r="5" cx="' + t.f2(here.x) + '" cy="' + t.f2(here.y) + '"/>';
      out += '<text class="lab" x="8" y="18" style="' + mix("fill", ONE, 82) + '">' + (vi ? "giữ B" : "B held") + '</text>';
      out += '<text class="lab" x="8" y="36" style="' + mix("fill", TWO, 82) + '">' + (vi ? "giữ C" : "C held") + "</text>";
      return out;
    }
  };
})());
