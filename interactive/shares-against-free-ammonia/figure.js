/* I2, chapter 10: the shares of a metal ion with 0 to 6 ammonia against the free ammonia, for four metals. Data to read. See figure.yaml. */
chbFigure("shares-against-free-ammonia", (function () {
  var W = 460, H = 290, X = 46, Y = 236, WIDE = 392, HIGH = 190, A = -6, B = 1;
  var INK = ["#64748B", "#0E7490", "#15803D", "#A16207", "#C2410C", "#BE123C", "#7C3AED"];
  var LOGS = [[2.795, 2.24, 1.73, 1.19, 0.75, 0.03], [2.11, 1.63, 1.05, 0.76, 0.18, -0.62],
    [4.311753861055754, 3.6693168805661123, 3.040602340114073, 2.30362797638389, -0.4621809049267259], [2.37, 2.44, 2.5, 2.15]];
  var NAME = { en: ["nickel(II)", "cobalt(II)", "copper(II)", "zinc(II)"], vi: ["nickel(II)", "cobalt(II)", "đồng(II)", "kẽm(II)"] };

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"/>'; }
  function shares(logs, x) {                                                 // x: log of the free ammonia; the largest term is taken out first
    var e = [0], n, top, all;
    for (n = 0; n < logs.length; n++) e.push(e[n] + logs[n] + x);
    top = Math.max.apply(null, e);
    e = e.map(function (a) { return Math.pow(10, a - top); });
    all = e.reduce(function (s, a) { return s + a; }, 0);
    return e.map(function (a) { return a / all; });
  }
  function px(x) { return X + WIDE * (x - A) / (B - A); }
  function py(s) { return Y - HIGH * s; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = shares(LOGS[v.metal - 1], v.x), best = 0, mean = 0;
      s.forEach(function (a, n) { mean += n * a; if (a > s[best]) best = n; });
      return { free: Math.pow(10, v.x), mean: mean, which: best, share: 100 * s[best], say: s[best] > 0.9 ? (best ? "full" : "bare") : s[best] > 0.6 ? "main" : "mixed" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", logs = LOGS[v.metal - 1], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, k, n, d, y, s = shares(logs, v.x), top = [], names = [];
      [0, 25, 50, 75, 100].forEach(function (a) { out.push(line("grid", X, py(a / 100), X + WIDE, py(a / 100)), text("num", X - 6, py(a / 100) + 4, String(a), "end")); });
      for (k = A; k <= B; k++) out.push(line("axis", px(k), Y, px(k), Y + 4), text("num", px(k), Y + 18, k === 0 ? "1" : k === 1 ? "10" : '10<tspan dy="-5" style="font-size:75%">−' + -k + "</tspan>"));
      out.push(line("axis", X, Y, X + WIDE, Y), text("lab", X, 22, (vi ? NAME.vi : NAME.en)[v.metal - 1], "start", ' style="font-weight:bold"'));
      out.push(text("num", X + WIDE, 22, vi ? "phần trăm số ion" : "percent of the ions", "end"), text("num", X + WIDE, H - 10, vi ? "ammonia tự do (mol/L)" : "free ammonia (mol/L)", "end"));
      for (n = 0; n <= logs.length; n++) {
        d = ""; top = [0, 0];
        for (i = 0; i <= 140; i++) {
          k = shares(logs, A + (B - A) * i / 140)[n];
          d += (i ? "L" : "M") + px(A + (B - A) * i / 140).toFixed(1) + " " + py(k).toFixed(1);
          if (k > top[1] + 1e-9) top = [i, k];
        }
        out.push('<path d="' + d + '" fill="none" stroke-width="2.2" ' + ink("stroke", INK[n]) + "/>");
        if (top[1] > 0.1) {
          k = Math.min(X + WIDE - 10, Math.max(X + 14, px(A + (B - A) * top[0] / 140)));
          y = top[1];
          // zinc: the tops of 2 and 3 lie on other curves, so their numbers stand on the free side of the falling part
          if (v.metal === 4 && (n === 2 || n === 3)) { d = n === 2 ? -1.9 : -1.5; k = px(d) + 8; y = shares(logs, d)[n]; }
          names.push(text("lab", k, py(y) - 6, String(n), "middle", ' font-weight="bold" ' + ink("fill", INK[n])));
        }
      }
      out.push('<line x1="' + px(v.x).toFixed(1) + '" y1="' + py(1) + '" x2="' + px(v.x).toFixed(1) + '" y2="' + Y + '" stroke-width="1.4" stroke-dasharray="5 4" ' + ink("stroke", "#B45309") + "/>");
      s.forEach(function (a, q) { if (a > 0.004) out.push('<circle cx="' + px(v.x).toFixed(1) + '" cy="' + py(a).toFixed(1) + '" r="4" ' + ink("fill", INK[q]) + "/>"); });
      return out.concat(names).join("");
    },
  };
})());
