/* F5, chapter 9: the well water with strong acid, in a closed bottle. All values are computed. The still twin is
   figs/F5/f5-09-read.py. */
chbFigure("drip-the-acid", (function () {
  var W = 440, H = 330, BLUE = "#1D4ED8", GREEN = "#0F6868", ORANGE = "#B45309", curve = null;
  // H+, Ca2+, CO3 2-, PO4 3-, NH3 are the stones; the same table as in examples/F5/bottle
  var WELL = [[0, [1, 0, 0, 0, 0]], [0, [0, 1, 0, 0, 0]], [0, [0, 0, 1, 0, 0]], [0, [0, 0, 0, 1, 0]], [0, [0, 0, 0, 0, 1]],
    [-14, [-1, 0, 0, 0, 0]], [10.329, [1, 0, 1, 0, 0]], [16.681, [2, 0, 1, 0, 0]], [12.346, [1, 0, 0, 1, 0]], [19.553, [2, 0, 0, 1, 0]],
    [21.721, [3, 0, 0, 1, 0]], [9.252, [1, 0, 0, 0, 1]], [11.435, [1, 1, 1, 0, 0]], [3.224, [0, 1, 1, 0, 0]], [15.085, [1, 1, 0, 1, 0]]];
  // The walk in logarithms. Each row is [lg K, how often each stone stands in it]. Totals in mmol/L. cap 0: no longest step.
  function walk(rows, totals, cap) {
    var n = totals.length, x = totals.map(function () { return -7; }), misses = [], steps = -1, left = 3, asked = 0, i, j, k;
    for (var turn = 0; turn < 100; turn++) {
      var f = totals.map(function (t) { return -t / 1000; }), size = totals.map(function (t) { return Math.abs(t) / 1000; });
      var a = totals.map(function () { return totals.map(function () { return 0; }); });
      var c = rows.map(function (r) {
        var lg = r[0];
        for (j = 0; j < n; j++) lg += r[1][j] * x[j];
        return Math.pow(10, lg);
      });
      rows.forEach(function (r, s) {
        for (j = 0; j < n; j++) {
          f[j] += r[1][j] * c[s];
          size[j] += Math.abs(r[1][j]) * c[s];
          for (k = 0; k < n; k++) a[j][k] += Math.LN10 * r[1][j] * r[1][k] * c[s];
        }
      });
      var miss = Math.max.apply(null, f.map(function (v, q) { return Math.abs(v) / size[q]; }));
      if (!isFinite(miss)) return { lost: true, misses: misses, asked: asked, steps: 0 };
      if (steps < 0) misses.push(miss);
      if (miss < 1e-9 && steps < 0) steps = turn;
      if (steps >= 0 && left-- === 0) break;                 // three more steps for the last digits
      for (j = 0; j < n; j++) for (i = j + 1; i < n; i++) {
        var q = a[i][j] / a[j][j];
        for (k = j; k < n; k++) a[i][k] -= q * a[j][k];
        f[i] -= q * f[j];
      }
      var d = [];
      for (j = n - 1; j >= 0; j--) {
        d[j] = -f[j];
        for (k = j + 1; k < n; k++) d[j] -= a[j][k] * d[k];
        d[j] /= a[j][j];
      }
      var far = Math.max.apply(null, d.map(Math.abs));
      if (turn === 0) asked = far;
      for (j = 0; j < n; j++) x[j] += cap && far > cap ? d[j] * cap / far : d[j];
    }
    return { x: x, mmol: c.map(function (v) { return 1000 * v; }), misses: misses, asked: asked, steps: steps };
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(a, b, words, how, size, colour) {
    return '<text x="' + a.toFixed(1) + '" y="' + b.toFixed(1) + '" font-size="' + (size || 12) + '" text-anchor="' + (how || "middle") + '" ' + (colour ? ink("fill", colour) : 'fill="currentColor"') + ">" + words + "</text>";
  }
  function water(acid) {
    var r = walk(WELL, [4.7 + acid, 2, 4.2, 0.1, 0.2], 1);
    return { pH: -r.x[0], bicarbonate: r.mmol[6], gas: r.mmol[7] };
  }
  function x(a) { return 52 + 74 * a; }
  function up(p) { return 160 - 28 * (p - 3); }
  function low(q) { return 292 - 21 * q; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = water(v.acid);
      r.say = v.acid === 0 ? "none" : r.pH > 5.5 ? "holds" : r.pH > 4.5 ? "last" : "gone";
      return r;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      if (!curve) for (curve = [], k = 0; k <= 100; k++) curve.push([k / 20, water(k / 20)]);
      function line(key, y, colour, dash) {
        return '<path d="M' + curve.map(function (p) { return x(p[0]).toFixed(1) + " " + y(p[1][key]).toFixed(1); }).join("L") + '" fill="none" stroke-width="2.2"' + (dash ? ' stroke-dasharray="7 4"' : "") + " " + ink("stroke", colour) + "/>";
      }
      function dot(a, b, colour) { return '<circle cx="' + a.toFixed(1) + '" cy="' + b.toFixed(1) + '" r="5" ' + ink("fill", colour) + "/>"; }
      out.push('<path d="M52 14V160H426M52 196V292H426" fill="none" stroke="currentColor" stroke-width="1.2"/>');
      [3, 4, 5, 6, 7, 8].forEach(function (p) { out.push('<path d="M47 ' + up(p) + 'H52" stroke="currentColor"/>' + text(43, up(p) + 4, String(p), "end")); });
      [0, 2, 4].forEach(function (q) { out.push('<path d="M47 ' + low(q) + 'H52" stroke="currentColor"/>' + text(43, low(q) + 4, String(q), "end")); });
      for (k = 0; k <= 5; k++) out.push('<path d="M' + x(k) + ' 160v5M' + x(k) + ' 292v5" stroke="currentColor"/>' + text(x(k), 309, String(k)));
      out.push(text(16, 22, "pH", "start") + text(58, 190, "mmol/L", "start") + text(237, 325, vi ? "acid đã thêm, mmol/L" : "acid added, mmol/L"));
      out.push(line("pH", up, BLUE) + line("bicarbonate", low, GREEN) + line("gas", low, ORANGE, true));
      out.push('<path d="M' + x(v.acid).toFixed(1) + ' 14V292" stroke="currentColor" stroke-width="1" stroke-dasharray="3 4"/>');
      out.push(dot(x(v.acid), up(m.pH), BLUE) + dot(x(v.acid), low(m.bicarbonate), GREEN) + dot(x(v.acid), low(m.gas), ORANGE));
      out.push(text(62, 238, "HCO₃⁻", "start", 13, GREEN) + text(62, 270, "CO₂", "start", 13, ORANGE));
      out.push(text(432, 325, vi ? "tính toán" : "computed", "end"));
      return out.join("");
    },
  };
})());
