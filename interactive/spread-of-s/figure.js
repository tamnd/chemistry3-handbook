/* F3, chapter 3: how far the standard deviation s of a small sample scatters. The readings come from one bell curve whose true
   standard deviation is 1. The samples and the exact law come from the Go model sims/F3/spread-of-s in the bundle of F3. The
   colours are those of the chapter (figs/F3/_f3_03.py), mixed with the ink of the page so that they are light on a dark page. */
chbFigure("spread-of-s", (function () {
  var W = 420, H = 284, READ = "#4C7391", MEAN = "#B3471B", SPREAD = "#5B3E8C";
  var X0 = 30, X1 = 236, X2 = 262, X3 = 402, Y0 = 240, Y1 = 104, TOP = 2.8, PLACES = 141;
  var CX = 210, SIGMA = 46, BASE = 52;

  function need(x, what) {
    if (x === null) throw new Error("the bundle F3 refuses " + what);
    return x;
  }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function Y(s) { return Y0 - (Y0 - Y1) * Math.min(s, TOP) / TOP; }
  function line(cls, x1, y1, x2, y2, style) {
    return '<line class="' + cls + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function text(cls, x, y, s, anchor) {
    return '<text class="' + cls + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function dot(x, y, r, colour, opacity) {
    return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" fill-opacity="' + opacity + '" style="' + ink("fill", colour) + '"/>';
  }
  function samples(v) { return need(chbSim.spreadOfS.samples(v.n, v.m, v.seed), "the samples"); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = samples(v), wide = v.n + 2, low = 0, i, law = 100 * need(chbSim.spreadOfS.below(v.n, 1), "the share");
      for (i = 0; i < v.m; i++) if (x[i * wide] < 1) low++;
      return { s: x[(v.m - 1) * wide], low: 100 * low / v.m, law: law, n: v.n, rule: 100 / Math.sqrt(2 * (v.n - 1)),
        say: v.m < 20 ? "few" : v.n >= 20 ? "many" : "low" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var x = samples(v), wide = v.n + 2, last = (v.m - 1) * wide, i, pts = [], mean = x[last + 1], s = x[last];

      /* the last sample under its bell */
      for (i = -34; i <= 34; i++) pts.push((CX + SIGMA * i / 10).toFixed(1) + "," + (BASE - 38 * Math.exp(-i * i / 200)).toFixed(1));
      out.push('<polyline class="alt" points="' + pts.join(" ") + '"/>', line("axis", CX - 3.6 * SIGMA, BASE, CX + 3.6 * SIGMA, BASE));
      for (i = 0; i < v.n; i++) out.push(dot(CX + SIGMA * Math.max(-3.6, Math.min(3.6, x[last + 2 + i])), BASE, 3.2, READ, 0.75));
      out.push(line("", CX + SIGMA * (mean - s), BASE + 13, CX + SIGMA * (mean + s), BASE + 13, ink("stroke", SPREAD) + ";stroke-width:2.6"));
      out.push(dot(CX + SIGMA * mean, BASE + 13, 3.2, MEAN, 1));
      out.push(text("num", 6, 14, vi ? "mẫu cuối cùng" : "the last sample", "start"));
      out.push(text("num", 6, 27, vi ? "và ±s quanh trung bình" : "and ±s about its mean", "start"));

      /* the s of each sample */
      var from = Math.max(30, v.m), X = function (k) { return X0 + 6 + (X1 - X0 - 12) * (k - 1) / (from - 1); };
      [0, 1, 2].forEach(function (k) {
        out.push(line("tick", X0 - 4, Y(k), X0, Y(k)), text("num", X0 - 7, Y(k) + 3.5, k === 0 ? "0" : k === 1 ? "σ" : "2σ", "end"));
      });
      out.push(line("", X0, Y(1), X3, Y(1), ink("stroke", MEAN) + ";stroke-width:1.2"));
      for (i = 0; i < v.m; i++) {
        s = x[i * wide];
        out.push(dot(X(i + 1), Y(s), i === v.m - 1 ? 3.6 : v.m > 150 ? 1.6 : 2.3, SPREAD, i === v.m - 1 ? 1 : 0.65));
      }
      out.push(line("axis", X0, Y0, X1, Y0), line("axis", X0, Y0, X0, Y1 - 6));
      out.push(text("lab it", X0 + 6, Y1 - 8, "s", "start"), text("num", X(1), Y0 + 15, 1), text("num", X(from), Y0 + 15, from));
      out.push(text("num", (X0 + X1) / 2, Y0 + 30, vi ? "số thứ tự của mẫu" : "number of the sample"));

      /* the heap of s, on the same axis, with the exact law */
      var step = m.rule > 30 ? 0.2 : m.rule > 15 ? 0.1 : 0.05, bins = [], most = 0, law = need(chbSim.spreadOfS.law(v.n, TOP, PLACES), "the law");
      for (i = 0; i < Math.round(TOP / step); i++) bins.push(0);
      for (i = 0; i < v.m; i++) { s = Math.floor(x[i * wide] / step); if (s < bins.length) bins[s]++; }
      for (i = 0; i < PLACES; i++) most = Math.max(most, law[i] * step);
      for (i = 0; i < bins.length; i++) most = Math.max(most, bins[i] / v.m);
      var size = (X3 - X2) / most;
      for (i = 0; i < bins.length; i++) {
        if (bins[i]) out.push('<rect x="' + X2 + '" y="' + t.f2(Y((i + 1) * step)) + '" width="' + t.f2(size * bins[i] / v.m) + '" height="' + t.f2(Math.max(0.8, Y(i * step) - Y((i + 1) * step) - 0.8)) +
          '" fill-opacity="0.45" style="' + ink("fill", SPREAD) + '"/>');
      }
      pts = [];
      for (i = 0; i < PLACES; i++) pts.push(t.f2(X2 + size * step * law[i]) + "," + t.f2(Y(TOP * i / (PLACES - 1))));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>', line("axis", X2, Y0, X2, Y1 - 6));
      out.push(text("num", X2, Y0 + 15, vi ? "các cột: những mẫu này" : "bars: these samples", "start"));
      out.push(text("num", X2, Y0 + 30, vi ? "đường cong: vô số mẫu" : "curve: endless samples", "start"));
      return out.join("");
    },
  };
})());
