/* F4, chapter 12: the layers of an InChI, and the drawings that fit after each one. RDKit 2026.09.3 with InChI 1.07.3 wrote the
   three lines and the lines of all the drawings; a drawing stands in a list when its layers up to there are the same. */
chbFigure("layer-by-layer", (function () {
  var W = 510, H = 236;
  /* a drawing: [atom, x, y] with y up and one bond as the unit, then [i, j, order] */
  var ETHANOL = [[["C", -0.87, -0.25], ["C", 0, 0.25], ["O", 0.87, -0.25]], [[0, 1, 1], [1, 2, 1]]];
  var ETHER = [[["C", -0.87, -0.25], ["O", 0, 0.25], ["C", 0.87, -0.25]], [[0, 1, 1], [1, 2, 1]]];
  var CHAIN = [["C", -1.3, -0.25], ["C", -0.43, 0.25], ["C", 0.43, -0.25], ["C", 1.3, 0.25]];
  /* the straight chain says nothing about the side; only the last layer, /b, bends it into the zigzag of the E form */
  var STRAIGHT = [["C", -1.29, 0], ["C", -0.43, 0], ["C", 0.43, 0], ["C", 1.29, 0]], BONDS = [[0, 1, 1], [1, 2, 2], [2, 3, 1]];
  var TWO = [STRAIGHT, BONDS], BENT = [CHAIN, BONDS], ONE = [STRAIGHT, [[0, 1, 2], [1, 2, 1], [2, 3, 1]]];
  var FORK = [[["C", -0.87, -0.5], ["C", 0, 0], ["C", 0.87, -0.5], ["C", 0, 1]], [[0, 1, 1], [1, 2, 1], [1, 3, 2]]];
  var SQUARE = [[["C", -0.5, -0.5], ["C", 0.5, -0.5], ["C", 0.5, 0.5], ["C", -0.5, 0.5]], [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 0, 1]]];
  var THREE = [[["C", -1, 0], ["C", 0, 0], ["C", 0.87, 0.5], ["C", 0.87, -0.5]], [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 1, 1]]];
  function alanine(a, b, c, d) {
    return [[["C", -1.3, 0.1], ["C", -0.43, -0.4], ["C", 0.43, 0.1], ["O", 0.43, 1.1], ["O", 1.3, -0.4], ["N", -0.43, -1.4]],
      [[0, 1, a], [1, 2, b], [2, 3, c], [2, 4, 1], [1, 5, d]]];
  }
  var KETO = alanine(1, 1, 2, 1), HAND = [KETO[0], KETO[1].map(function (b) { return b[1] === 5 ? [1, 5, "wedge"] : b; })];
  var M = [
    { name: "ethanol", layers: ["C2H6O", "/c1-2-3", "/h3H,2H2,1H3"], fit: [[ETHANOL, ETHER], [ETHANOL], [ETHANOL]], count: [2, 1, 1], left: [0, 1, 1] },
    { name: "E-but-2-ene", layers: ["C4H8", "/c1-3-4-2", "/h3-4H,1-2H3", "/b4-3+"], fit: [[TWO, ONE, FORK, SQUARE, THREE], [TWO, ONE], [TWO], [BENT]], count: [5, 2, 1, 1], left: [0, 0, 2, 1] },
    { name: "L-alanine", layers: ["C3H7NO2", "/c1-2(4)3(5)6", "/h2H,4H2,1H3,(H,5,6)", "/t2-/m0/s1"],
      fit: [[], [KETO, alanine(1, 1, 1, 2), alanine(1, 2, 1, 1), alanine(2, 1, 1, 1)], [KETO], [HAND]], count: [391, 4, 1, 1], left: [0, 0, 2, 1] },
  ];
  var WORDS = { en: ["the formula", "the bonds", "the hydrogens", "the mark"], vi: ["công thức", "các liên kết", "các hydrogen", "dấu"] };

  function pick(v) { var m = M[v.molecule - 1]; return { m: m, k: Math.min(v.layers, m.layers.length) - 1 }; }
  function small(d, cx, cy, s, t) {
    var out = "", P = d[0].map(function (a) { return [cx + s * a[1], cy - s * a[2]]; });
    d[1].forEach(function (b) {
      var p = P[b[0]], q = P[b[1]], l = Math.hypot(q[0] - p[0], q[1] - p[1]), n = [-(q[1] - p[1]) / l, (q[0] - p[0]) / l];
      if (b[2] === "wedge") out += '<path fill="currentColor" d="M' + t.f2(p[0]) + " " + t.f2(p[1]) + "L" + t.f2(q[0] - 5 * n[0]) + " " + t.f2(q[1] - 5 * n[1]) + "L" + t.f2(q[0] + 5 * n[0]) + " " + t.f2(q[1] + 5 * n[1]) + 'Z"/>';
      else (b[2] === 2 ? [-2, 2] : [0]).forEach(function (o) {
        out += '<line stroke="currentColor" stroke-width="1.4" x1="' + t.f2(p[0] + o * n[0]) + '" y1="' + t.f2(p[1] + o * n[1]) + '" x2="' + t.f2(q[0] + o * n[0]) + '" y2="' + t.f2(q[1] + o * n[1]) + '"/>';
      });
    });
    d[0].forEach(function (a, i) {
      out += '<circle class="body" cx="' + t.f2(P[i][0]) + '" cy="' + t.f2(P[i][1]) + '" r="7"/><text class="num" x="' + t.f2(P[i][0]) + '" y="' + t.f2(P[i][1] + 3.5) + '" text-anchor="middle">' + a[0] + "</text>";
    });
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = pick(v), n = p.m.count[p.k], s = p.m.left[p.k];
      return { drawings: n, substances: s, say: n > 1 ? "many" : s === 2 ? "twins" : v.layers > p.m.layers.length ? "enough" : "one" };
    },
    draw: function (v, m, t) {
      var p = pick(v), w = WORDS[t.lang === "vi" ? "vi" : "en"], out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, n = m.drawings;
      out += '<text class="lab" x="20" y="24" font-weight="bold">' + p.m.name + '</text><text class="num" x="20" y="42">InChI=1S/</text>';
      p.m.layers.forEach(function (s, k) {
        var y = 50 + 45 * k, on = k <= p.k;
        out += (on ? '<rect class="fill-soft" x="20" y="' + y + '" width="172" height="22" rx="4"/>' : "") + '<rect class="' + (on ? "line" : "grid") + '" style="fill:none" x="20" y="' + y + '" width="172" height="22" rx="4"/>';
        if (on) out += '<text style="font-size:11.5px;font-family:ui-monospace,Menlo,Consolas,monospace" fill="currentColor" x="106" y="' + (y + 15) + '" text-anchor="middle">' + s + "</text>";
        out += '<text class="num" x="106" y="' + (y + 34) + '" text-anchor="middle">' + w[k] + "</text>";
      });
      out += '<line class="grid" x1="212" y1="16" x2="212" y2="222"/><text style="font-size:24px" fill="currentColor" x="355" y="38" text-anchor="middle">' + n + "</text>";
      if (n > 100) for (i = 0; i < n; i++) out += '<rect class="fill-a" x="' + (229 + 9.2 * (i % 28)).toFixed(1) + '" y="' + (62 + 9.2 * Math.floor(i / 28)).toFixed(1) + '" width="7.2" height="7.2"/>';
      else p.m.fit[p.k].forEach(function (d, j, all) {
        var many = all.length > 3, top = many ? Math.ceil(all.length / 2) : all.length, row = many && j >= top ? 1 : 0, c = row ? all.length - top : top, q = row ? j - top : j;
        out += small(d, 355 + 90 * (q - (c - 1) / 2) * (c === 2 ? 1.3 : 1), many ? 92 + 84 * row : 130, many ? 24 : c === 1 ? 40 : 34, t);
      });
      return out;
    },
  };
})());
