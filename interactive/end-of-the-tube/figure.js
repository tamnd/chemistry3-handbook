/* T4, chapter 9: ethane, ethene and soot against the time in the tube. The rate of ethane is the model of the chapter, the way back comes from the equilibrium at
   2 bar with half a molecule of steam for each ethane, and the rate of the soot is invented. Fourth-order steps of 0.5 ms. */
chbFigure("end-of-the-tube", (function () {
  var W = 440, H = 300, LEFT = 46, TOP = 38, WIDE = 330, HIGH = 206, GAS = 8.314462618, N = 2000, DT = 0.0005, BAR = 2, STEAM = 0.5;
  var INKS = ["#465B73", "#0F6868", "#3F3F46"];

  function run(celsius) {
    var t = celsius + 273.15, k = 4.5e13 * Math.exp(-272e3 / (GAS * t)), s = 1.6e9 * Math.exp(-200e3 / (GAS * t));
    var big = Math.exp(-(136940 + 19.75 * (t - 298.15) - t * (120.64 + 19.75 * Math.log(t / 298.15))) / (GAS * t));
    function slope(b, c) {
      var a = 1 - b - c, h = b + 3 * c;
      return [k * (a - b * h * BAR / ((a + b + h + STEAM) * big)) - s * b, s * b];
    }
    var b = 0, c = 0, rows = [[1, 0, 0]], best = 0, i, p, q, r, u;
    for (i = 0; i < N; i++) {
      p = slope(b, c); q = slope(b + DT * p[0] / 2, c + DT * p[1] / 2); r = slope(b + DT * q[0] / 2, c + DT * q[1] / 2); u = slope(b + DT * r[0], c + DT * r[1]);
      b += DT * (p[0] + 2 * q[0] + 2 * r[0] + u[0]) / 6;
      c += DT * (p[1] + 2 * q[1] + 2 * r[1] + u[1]) / 6;
      rows.push([1 - b - c, b, c]);
      if (b > rows[best][1]) { best = i + 1; }
    }
    return { rows: rows, best: best * DT };
  }
  function across(s) { return LEFT + WIDE * s; }
  function up(x) { return TOP + HIGH * (1 - x); }
  function line(kind, a, b, c, d) { return '<line class="' + kind + '" x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + c.toFixed(1) + '" y2="' + d.toFixed(1) + '"/>'; }
  function text(kind, x, y, s, side, more) { return '<text class="' + kind + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" ' + (more || "") + ">" + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = run(v.c), here = f.rows[Math.round(v.t / DT)];
      return { ethane: 100 * here[0], ethene: 100 * here[1], soot: 100 * here[2], best: f.best, say: f.best >= 1 ? "slow" : v.t < 0.6 * f.best ? "early" : v.t <= 1.4 * f.best ? "good" : "late" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f = run(v.c), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, base = TOP + HIGH;
      for (k = 0; k <= 5; k++) {
        out.push(line("grid", across(k / 5), TOP, across(k / 5), base), text("num", across(k / 5), base + 16, t.num(k / 5, k % 5 ? 1 : 0)));
        out.push(line("grid", LEFT, up(k / 5), LEFT + WIDE, up(k / 5)), text("num", LEFT - 6, up(k / 5) + 4, t.num(20 * k, 0), "end"));
      }
      out.push(line("axis", LEFT, TOP, LEFT, base), line("axis", LEFT, base, LEFT + WIDE, base));
      var ends = [0, 1, 2].map(function (j) {
        var d = f.rows.filter(function (r, i) { return i % 10 === 0; }).map(function (r, i) { return across(i * 10 * DT).toFixed(1) + " " + up(r[j]).toFixed(1); });
        out.push('<path fill="none" stroke="' + INKS[j] + '" stroke-width="2.6" style="stroke:color-mix(in srgb, ' + INKS[j] + ' 70%, var(--ink, #1a1a1a))" d="M' + d.join("L") + '"/>');
        return [j, up(f.rows[N][j]) + 4];
      }).sort(function (a, b) { return a[1] - b[1]; });
      for (k = 1; k < 3; k++) { ends[k][1] = Math.max(ends[k][1], ends[k - 1][1] + 15); }
      if (ends[2][1] > base + 4) { ends[2][1] = base + 4; ends[1][1] = Math.min(ends[1][1], base - 11); ends[0][1] = Math.min(ends[0][1], base - 26); }
      ends.forEach(function (e) { out.push(text("lab", LEFT + WIDE + 8, e[1], [["ethane", "ethene", "soot"], ["ethane", "ethene", "muội"]][vi ? 1 : 0][e[0]], "start")); });
      out.push('<line x1="' + across(v.t).toFixed(1) + '" y1="' + TOP + '" x2="' + across(v.t).toFixed(1) + '" y2="' + base + '" stroke="#D9480F" stroke-width="2.6" stroke-dasharray="2 4"/>');
      out.push('<circle class="dot" r="4.5" cx="' + across(v.t).toFixed(1) + '" cy="' + up(m.ethene / 100).toFixed(1) + '"/>');
      out.push(text("lab", 12, 20, vi ? "trong 100 phân tử ethane" : "of 100 molecules of ethane", "start"));
      out.push(text("lab", LEFT + WIDE / 2, base + 38, vi ? "thời gian trong ống, s (đường chấm: cuối ống)" : "time in the tube, s (dotted: the end of the tube)"));
      return out.join("");
    }
  };
})());
