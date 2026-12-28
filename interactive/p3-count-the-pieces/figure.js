/* P3, chapter 11: one, two or three pieces from each unit in a beaker, and the lowering that was measured. See figure.yaml. */
chbFigure("p3-count-the-pieces", (function () {
  var SUGAR = "#BE123C", PLUS = "#7C3AED", LESS = "#4D7C0F", WATER = "#0D7C72", BRINE = "#B45309";
  /* mol in 1 kg of water, lowering for each mole in K */
  var ROWS = [[[0.05, 1.87], [0.1, 1.88], [0.2, 1.9], [0.4, 1.94], [0.5, 1.96], [0.7, 2.0], [1.0, 2.06]],
    [[0.1, 3.478], [0.2, 3.424], [0.4, 3.38], [0.7, 3.36], [1.0, 3.37], [2.0, 3.45], [3.0, 3.605], [4.0, 3.785], [5.2, 4.061]],
    [[0.01, 5.112], [0.025, 4.966], [0.05, 4.886], [0.1, 4.832], [0.15, 4.81], [0.2, 4.78], [0.3, 4.78], [0.5, 4.98], [1.0, 5.85]]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function way(pts) { return pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" "); }
  function path(pts, hex, width, more) { return '<polyline points="' + way(pts) + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function area(pts, hex, opacity) { return '<polygon points="' + way(pts) + '" fill="' + hex + '" fill-opacity="' + opacity + '"/>'; }
  function dot(p, r, hex) { return '<circle cx="' + f1(p[0]) + '" cy="' + f1(p[1]) + '" r="' + r + '" style="' + ink("fill", hex) + '"/>'; }
  /* a frame: box in pixels, ranges and ticks [value, words] */
  function frame(l, r, t, b, xr, yr, xt, yt) {
    var g = { x: function (v) { return l + (r - l) * (v - xr[0]) / (xr[1] - xr[0]); }, y: function (v) { return b - (b - t) * (v - yr[0]) / (yr[1] - yr[0]); } }, out = "";
    yt.forEach(function (k) { out += '<line class="grid" x1="' + l + '" y1="' + f1(g.y(k[0])) + '" x2="' + r + '" y2="' + f1(g.y(k[0])) + '"/>' + text(l - 5, g.y(k[0]) + 4, k[1], 'text-anchor="end"'); });
    xt.forEach(function (k) { out += '<line class="axis" x1="' + f1(g.x(k[0])) + '" y1="' + b + '" x2="' + f1(g.x(k[0])) + '" y2="' + (b + 4) + '"/>' + text(g.x(k[0]), b + 16, k[1], 'text-anchor="middle"'); });
    g.at = function (p) { return [g.x(p[0]), g.y(p[1])]; };
    g.out = out + '<line class="axis" x1="' + l + '" y1="' + b + '" x2="' + r + '" y2="' + b + '"/><line class="axis" x1="' + l + '" y1="' + b + '" x2="' + l + '" y2="' + t + '"/>';
    return g;
  }
  /* how many kelvin a solution of m mol/kg freezes below pure water; the lowering for each mole is straight between two rows */
  function low(rows, m) {
    var i = 1, a, b;
    if (m <= rows[0][0]) return m * rows[0][1];
    while (i < rows.length - 1 && m > rows[i][0]) i += 1;
    a = rows[i - 1]; b = rows[i];
    return m * (a[1] + (m - a[0]) / (b[0] - a[0]) * (b[1] - a[1]));
  }
  /* thirty places in the beaker, one near the other in no order */
  function place(k) { return [37 + 37 * (k % 5) + 7 * ((k * 7) % 3 - 1), 73 + 27 * Math.floor(k / 5) + 3 * ((k * 5) % 3 - 1)]; }
  function disc(p, r, hex, sign) {
    return '<circle cx="' + f1(p[0]) + '" cy="' + f1(p[1]) + '" r="' + r + '" fill="' + hex + '" stroke="#1C1F26" stroke-width="1"/>' +
      '<text x="' + f1(p[0]) + '" y="' + f1(p[1] + 4) + '" text-anchor="middle" fill="#FFFFFF" style="font-size:11px;fill:#FFFFFF">' + sign + "</text>";
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 476 250",
    model: function (v) {
      var real = low(ROWS[v.s - 1], v.b);
      return { n: v.s * Math.round(10 * v.b), ideal: 1.86 * v.s * v.b, real: real, i: real / (1.86 * v.b), say: ["sugar", "salt", "three"][v.s - 1] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="250"/>', k, p, j, g, pts = [], b;
      out += area([[12, 222], [212, 222], [212, 52], [12, 52]], WATER, 0.16) + path([[12, 30], [12, 222], [212, 222], [212, 30]], "#111827", 2.4) + path([[12, 52], [212, 52]], WATER, 1.4);
      for (k = 0; k < m.n; k++) {
        p = place((k * 7) % 30);
        if (v.s === 1) out += disc([p[0] - 5, p[1]], 7, SUGAR, "") + disc([p[0] + 6, p[1] + 3], 7, SUGAR, "");
        else { j = k % v.s; out += j === 0 ? disc(p, 8, PLUS, v.s === 3 ? "2+" : "+") : disc(p, 10, LESS, "−"); }
      }
      out += text(112, 242, m.n + (vi ? " hạt" : m.n === 1 ? " particle" : " particles"), 'text-anchor="middle"');
      g = frame(262, 440, 26, 208, [0, 1], [0, 6], [[0, "0"], [0.5, "0.5"], [1, "1"]], [[0, "0"], [1, "1"], [2, "2"], [3, "3"], [4, "4"], [5, "5"], [6, "6"]]);
      out += g.out;
      for (j = 1; j <= 3; j++) out += path([g.at([0, 0]), g.at([1, 1.86 * j])], "#6B7280", j === v.s ? 1.8 : 0.9, 'stroke-dasharray="4 3"') + text(446, g.y(1.86 * j) + 4, "× " + j);
      for (b = 0; b <= 1.0001; b += 0.02) pts.push(g.at([b, low(ROWS[v.s - 1], b)]));
      out += path(pts, v.s === 1 ? SUGAR : BRINE, 2.6) + dot(g.at([v.b, m.ideal]), 3.5, "#6B7280") + dot(g.at([v.b, m.real]), 5, v.s === 1 ? SUGAR : BRINE);
      return decimals(out + text(236, 13, vi ? "độ hạ điểm đông, K" : "lowering of the freezing point, K") + text(351, 246, vi ? "mol trong 1 kg nước" : "moles in 1 kg of water", 'text-anchor="middle"'), t);
    }
  };
})());
