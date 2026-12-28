/* M2, chapter 3: three packed layers from above, laid one after the other. The third one lies over the balls of the first or over its free hollows.
   The still picture is figs/M2/m2-03-layers.py (m2-03-third-layer-has-a-choice). One unit is the distance d of two balls that touch. */
chbFigure("third-layer-has-a-choice", (function () {
  var W = 440, H = 290, D = 46, R3 = Math.sqrt(3), INK = "#1F2328";
  var FILL = { A: "#93BABA", B: "#E5C28C", C: "#BD9FEE" };
  function patch(letter, na, nb) {
    var k = "ABC".indexOf(letter), out = [], i, j;
    for (j = 0; j < nb; j++) for (i = 0; i < na; i++) out.push([0.5 * k + i + 0.5 * (j % 2), k * R3 / 6 + j * R3 / 2]);
    return out;
  }
  // The second layer is a ball with its six neighbours, and the third one has three balls in hollows of the second.
  var low = patch("A", 5, 5), mid = [], tops = { A: [], C: [] }, n, b = [1.5, R3 / 6 + R3 / 2];
  b[0] += 0.5;
  mid.push(b);
  for (n = 0; n < 6; n++) mid.push([b[0] + Math.cos(n * Math.PI / 3), b[1] + Math.sin(n * Math.PI / 3)]);
  function near(p) { return Math.min.apply(null, low.map(function (q) { return Math.hypot(p[0] - q[0], p[1] - q[1]); })); }
  for (n = 0; n < 6; n++) {
    var w = (30 + 60 * n) * Math.PI / 180, p = [b[0] + Math.cos(w) / R3, b[1] + Math.sin(w) / R3];
    tops[near(p) < 1e-6 ? "A" : "C"].push(p);
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var top = v.choice === 1 ? "A" : "C", over = v.layers < 3 ? 0 : tops[top].filter(function (p) { return near(p) < 1e-6; }).length;
      return { over: over, say: v.layers === 1 ? "one" : v.layers === 2 ? "two" : v.choice === 1 ? "aba" : "abc" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", top = v.choice === 1 ? "A" : "C", layers = [["A", low], ["B", mid], [top, tops[top]]].slice(0, v.layers);
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, k;
      layers.forEach(function (l, at) {
        l[1].forEach(function (p) {
          var x = 38 + D * p[0], y = 240 - D * p[1];
          var free = layers.slice(at + 1).every(function (o) { return o[1].every(function (q) { return Math.hypot(p[0] - q[0], p[1] - q[1]) > 0.66; }); });
          out += '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="' + D / 2 + '" fill="' + FILL[l[0]] + '" stroke="' + INK + '"/>';
          if (free) out += '<text x="' + t.f2(x) + '" y="' + t.f2(y + 5) + '" text-anchor="middle" font-size="14" fill="' + INK + '">' + l[0] + "</text>";
        });
      });
      out += '<text class="lab" x="305" y="62">' + (vi ? "nhìn từ bên cạnh" : "from the side") + "</text>";
      for (k = 0; k < layers.length; k++) {
        out += '<text class="lab" x="292" y="' + (195 - 38 * k) + '">' + layers[k][0] + "</text>";
        for (i = 0; i < 4 - k; i++) out += '<circle cx="' + t.f2(322 + 30 * (i + "ABC".indexOf(layers[k][0]) / 3)) + '" cy="' + (190 - 38 * k) + '" r="9.5" fill="' + FILL[layers[k][0]] + '" stroke="' + INK + '"/>';
      }
      out += '<text class="lab" x="322" y="235">' + layers.map(function (l) { return l[0]; }).join(" ") + "</text>";
      return out;
    },
  };
})());
