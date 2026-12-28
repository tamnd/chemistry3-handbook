/* F5, chapter 9: a bottle with hydrogencarbonate and carbon dioxide, counted with four sets of stones. The amounts are solved
   from the table of the chosen set, so nobody has told the figure that they are the same. The still twin is figs/F5/f5-09-words.py. */
chbFigure("choose-the-stones", (function () {
  var W = 440, H = 300, BLUE = "#1D4ED8", GREEN = "#0F6868";
  // rows: H+, CO3 2-, OH-, HCO3-, CO2
  var SETS = [
    [["H⁺", "CO₃²⁻"], [[0, [1, 0]], [0, [0, 1]], [-14, [-1, 0]], [10.329, [1, 1]], [16.681, [2, 1]]]],
    [["H⁺", "HCO₃⁻"], [[0, [1, 0]], [-10.329, [-1, 1]], [-14, [-1, 0]], [0, [0, 1]], [6.352, [1, 1]]]],
    [["H⁺", "CO₂"], [[0, [1, 0]], [-16.681, [-2, 1]], [-14, [-1, 0]], [-6.352, [-1, 1]], [0, [0, 1]]]],
    [["OH⁻", "CO₂"], [[-14, [-1, 0]], [11.319, [2, 1]], [0, [1, 0]], [7.648, [1, 1]], [0, [0, 1]]]]];
  var NAMES = ["H⁺", "CO₃²⁻", "OH⁻", "HCO₃⁻", "CO₂"], ORDER = [0, 2, 1, 3, 4];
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

  function totals(set, gas) {
    var r = SETS[set - 1][1];
    return [0, 1].map(function (j) { return 2 * r[3][1][j] + gas * r[4][1][j]; });
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(a, b, words, how, size, colour) {
    return '<text x="' + a.toFixed(1) + '" y="' + b.toFixed(1) + '" font-size="' + (size || 12) + '" text-anchor="' + (how || "middle") + '" ' + (colour ? ink("fill", colour) : 'fill="currentColor"') + ">" + words + "</text>";
  }
  function minus(words) { return String(words).replace("-", "−"); }
  function short(q) {
    if (q >= 0.01) return q.toPrecision(3);
    var e = Math.floor(Math.log10(q)), up = "⁰¹²³⁴⁵⁶⁷⁸⁹";
    return (q / Math.pow(10, e)).toFixed(1) + " · 10⁻" + String(-e).replace(/\d/g, function (d) { return up.charAt(+d); });
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var t = totals(v.set, v.gas), r = walk(SETS[v.set - 1][1], t, 1);
      return { one: t[0], two: t[1], pH: 3 - Math.log10(r.mmol[0]), bicarbonate: r.mmol[3], gas: r.mmol[4],
        say: ["first", "second", "third", "fourth"][v.set - 1] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = SETS[v.set - 1], sum = totals(v.set, v.gas), r = walk(s[1], sum, 1), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(text(16, 22, (vi ? "viên gạch: " : "stones: ") + s[0][0] + (vi ? " và " : " and ") + s[0][1], "start", 14, BLUE));
      var X = [16, 120, 185, 258];
      out.push(text(X[1], 46, s[0][0]) + text(X[2], 46, s[0][1]) + text(X[3], 46, "lg K"));
      out.push(text(300, 46, vi ? "lượng, mmol/L" : "amount, mmol/L", "start", 12, GREEN));
      out.push('<path d="M12 54H428" stroke="currentColor" stroke-width="1"/>');
      ORDER.forEach(function (k, i) {
        var y = 76 + 32 * i, q = s[1][k], lit = q[0] === 0;
        if (lit) out.push('<rect x="10" y="' + (y - 18) + '" width="272" height="26" fill="' + BLUE + '" fill-opacity="0.12"/>');
        out.push(text(X[0], y, NAMES[k], "start", 14));
        q[1].forEach(function (n, j) { if (n) out.push(text(X[1 + j], y, minus(n), "middle", 14)); });
        out.push(text(X[3], y, minus(q[0] ? q[0].toFixed(3) : 0), "middle", 14));
        out.push(text(300, y, short(r.mmol[k]), "start", 14, GREEN));
      });
      out.push('<path d="M12 218H282" stroke="currentColor" stroke-width="1"/>');
      out.push(text(X[0], 240, vi ? "tổng" : "in all", "start", 14) + text(X[1], 240, minus(sum[0].toFixed(1)), "middle", 14) + text(X[2], 240, minus(sum[1].toFixed(1)), "middle", 14));
      out.push(text(300, 240, "pH " + m.pH.toFixed(2), "start", 14, GREEN));
      out.push(text(16, 268, vi ? "bên trái: đổi theo bộ gạch" : "left: changes with the stones", "start", 12, BLUE));
      out.push(text(16, 286, vi ? "bên phải: chỉ đổi khi nước đổi" : "right: changes only when the water changes", "start", 12, GREEN));
      out.push(text(428, 286, vi ? "tính toán" : "computed", "end"));
      return decimals(out.join(""), t);
    },
  };
})());
