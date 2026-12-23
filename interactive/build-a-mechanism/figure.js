/* P4, chapter 4: four steps to switch on and off, their table and their curves; see figure.yaml. The colours are those of the volume. */
chbFigure("build-a-mechanism", (function () {

  var W = 460, H = 244, K = [0.30, 0.10, 0.50, 0.05], END = 30, N = 1200;    // 1/min and L/(mmol min)
  var NAME = ["A", "I", "B", "P"], COL = ["#1D4ED8", "#86198F", "#BE123C", "#B45309"];
  var ROWS = [[-1, 1, 0, 0], [1, -1, -1, 1], [0, 0, -1, 1], [0, 0, 1, -1]];
  var HEAD = ["A \u2192 I", "I \u2192 A", "I+B \u2192 P", "P \u2192 I+B"];

  function slope(y, on) {
    var r = [on[0] * K[0] * y[0], on[1] * K[1] * y[1], on[2] * K[2] * y[1] * y[2], on[3] * K[3] * y[3]];
    return ROWS.map(function (row) { return row[0] * r[0] + row[1] * r[1] + row[2] * r[2] + row[3] * r[3]; });
  }
  function run(on) {
    var h = END / N, y = [1, 0, 1, 0], all = [y], k, a, b, c, d;
    function go(u, f) { return y.map(function (v, j) { return v + f * u[j]; }); }
    for (k = 0; k < N; k++) {
      a = slope(y, on); b = slope(go(a, h / 2), on); c = slope(go(b, h / 2), on); d = slope(go(c, h), on);
      y = y.map(function (v, j) { return v + h * (a[j] + 2 * b[j] + 2 * c[j] + d[j]) / 6; });
      all.push(y);
    }
    return all;
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var on = [v.s1, v.b1, v.s2, v.b2], y = run(on), last = y[N], n = v.s1 + v.b1 + v.s2 + v.b2;
      return { on: on, y: y, n: n, sums: 4 - (v.s1 || v.b1 ? 1 : 0) - (v.s2 || v.b2 ? 1 : 0), p: last[3], i: last[1],
        say: !v.s1 ? "idle" : !v.s2 ? "hidden" : n < 4 ? "oneway" : "all" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", x0 = 30, cw = 46, y0 = 66, rh = 30, L = 262, R = 432, T = 40, B = 196;
      function X(a) { return L + (R - L) * a / END; }
      function Y(c) { return B - (B - T) * c; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      HEAD.forEach(function (h, j) {
        var x = x0 + cw * (j + 0.5), o = m.on[j];
        out.push(text("num", x, y0 - 24, h, "middle", o ? "" : ' opacity="0.35"'));
        out.push(text("num", x, y0 - 8, o ? "r" + ["\u2081", "\u208B\u2081", "\u2082", "\u208B\u2082"][j] : (vi ? "tắt" : "off"), "middle", o ? ' font-style="italic"' : ' opacity="0.5"'));
      });
      out.push(line("axis", 8, y0, x0 + 4 * cw + 2, y0));
      ROWS.forEach(function (row, i) {
        var y = y0 + rh * (i + 0.5) + 4;
        out.push(text("lab", 18, y, NAME[i], "middle", " " + ink("fill", COL[i])));
        row.forEach(function (n, j) { if (m.on[j]) out.push(text("lab", x0 + cw * (j + 0.5), y, n === 0 ? "\u00B7" : (n > 0 ? "+" : "\u2212") + "1")); });
        out.push(line("grid", 8, y0 + rh * (i + 1), x0 + 4 * cw + 2, y0 + rh * (i + 1)));
      });
      [0, 0.5, 1].forEach(function (c) { if (c) out.push(line("grid", L, Y(c), R, Y(c))); out.push(text("num", L - 6, Y(c) + 3.5, t.num(c, c === 0.5 ? 1 : 0), "end")); });
      [0, 10, 20, 30].forEach(function (a) { out.push(text("num", X(a), B + 14, t.num(a, 0))); });
      out.push(line("axis", L, B, R + 6, B), line("axis", L, B, L, T - 8));
      out.push(text("lab", R + 6, B + 30, '<tspan class="it">t</tspan> (min)', "end"), text("lab", L + 6, T - 12, '<tspan class="it">c</tspan> (mmol/L)', "start"));
      // the letters stand at the right end; two that are closer than 11 are moved apart
      var ends = [0, 1, 2, 3].map(function (j) { return [Y(m.y[N][j]) + 4, j]; }).sort(function (a, b) { return a[0] - b[0]; }), k;
      for (k = 1; k < 4; k++) ends[k][0] = Math.max(ends[k][0], ends[k - 1][0] + 11);
      var over = ends[3][0] - (B + 4);
      if (over > 0) { ends[3][0] -= over; for (k = 2; k >= 0; k--) ends[k][0] = Math.min(ends[k][0], ends[k + 1][0] - 11); }
      [0, 2, 3, 1].forEach(function (j) {
        var pts = [], q;
        for (q = 0; q <= N; q += 10) pts.push(t.f2(X(END * q / N)) + "," + t.f2(Y(m.y[q][j])));
        out.push('<polyline fill="none" stroke-width="2"' + (j === 2 ? ' stroke-dasharray="5 4"' : "") + " " + ink("stroke", COL[j]) + ' points="' + pts.join(" ") + '"/>');
      });
      ends.forEach(function (e) { out.push(text("lab", R + 8, e[0], NAME[e[1]], "start", " " + ink("fill", COL[e[1]]))); });
      return out.join("");
    },
  };
})());
