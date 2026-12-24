/* F5, chapter 10: when the last copy of a cell goes, in a thousand cells. The reader sets how many copies a cell has at the start. The
   dice are the generator PCG of the Go library, rebuilt with whole numbers of any length; see figure.yaml. The still twin is
   figs/F5/f5-10-time-of-the-last.py. */
chbFigure("time-of-the-last", (function () {
  var W = 460, H = 268, X0 = 46, X1 = 446, Y0 = 220, Y1 = 48, TOP = 310, BAR = "#1D4ED8", CURVE = "#B45309", LIFE = 10 / Math.LN2;
  var ONE = BigInt(1), BIG = (ONE << BigInt(128)) - ONE, WORD = (ONE << BigInt(64)) - ONE, HALF = BigInt(64), LOW53 = (ONE << BigInt(53)) - ONE;
  var TIMES = (BigInt("2549297995355413924") << HALF) | BigInt("4865540595714422341");
  var PLUS = (BigInt("6364136223846793005") << HALF) | BigInt("1442695040888963407"), MIX = BigInt("15750249268501108917");
  var kept = {};

  function dice(seed) {
    var state = BigInt(seed) << HALF;
    return function () {
      state = (state * TIMES + PLUS) & BIG;
      var hi = state >> HALF, lo = state & WORD;
      hi ^= hi >> BigInt(32);
      hi = (hi * MIX) & WORD;
      hi ^= hi >> BigInt(48);
      hi = (hi * (lo | ONE)) & WORD;
      return Number(hi & LOW53) / 9007199254740992;
    };
  }
  function run(n) {
    if (kept[n]) return kept[n];
    var r = dice(10), bins = [], sum = 0, i, j, t;
    for (i = 0; i < 30; i++) bins.push(0);
    for (i = 0; i < 1000; i++) {
      for (t = 0, j = n; j > 0; j--) t += -Math.log(1 - r()) * LIFE / j;
      sum += t;
      if (t < 150) bins[Math.floor(t / 5)] += 1;
    }
    kept[n] = { bins: bins, mean: sum / 1000 };
    return kept[n];
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function px(t) { return X0 + (X1 - X0) * t / 150; }
  function py(n) { return Y0 - (Y0 - Y1) * n / TOP; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var exact = 0, i, curve = 10 * Math.log2(v.n);
      for (i = 1; i <= v.n; i++) exact += LIFE / i;
      return { mean: run(v.n).mean, exact: exact, curve: curve, late: Math.round(exact - curve), say: v.n === 1 ? "one" : v.n < 10 ? "few" : "many" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", x;
      [0, 100, 200, 300].forEach(function (n) {
        out.push('<line class="ref" x1="' + X0 + '" x2="' + X1 + '" y1="' + py(n).toFixed(1) + '" y2="' + py(n).toFixed(1) + '"/>');
        out.push(text("num", X0 - 6, py(n) + 4, n, "end"));
      });
      run(v.n).bins.forEach(function (n, i) {
        if (n) out.push('<rect fill-opacity="0.35" stroke-width="1" ' + ink("fill", BAR) + ' stroke="' + BAR + '" x="' + px(5 * i).toFixed(1) + '" y="' + py(n).toFixed(1) + '" width="' + (px(5) - px(0)).toFixed(1) + '" height="' + (Y0 - py(n)).toFixed(1) + '"/>');
      });
      [0, 30, 60, 90, 120, 150].forEach(function (k) {
        out.push('<line class="tick" x1="' + px(k).toFixed(1) + '" x2="' + px(k).toFixed(1) + '" y1="' + Y0 + '" y2="' + (Y0 + 5) + '"/>');
        out.push(text("num", px(k), Y0 + 19, k));
      });
      out.push(text("lab", (X0 + X1) / 2, H - 8, vi ? "số phút đến khi bản cuối cùng mất" : "minutes until the last copy goes"));
      out.push(text("lab", X0 - 38, 16, vi ? "số tế bào" : "cells", "start"));
      x = px(m.mean);
      out.push('<line stroke-width="2.6" ' + ink("stroke", BAR) + ' x1="' + x.toFixed(1) + '" x2="' + x.toFixed(1) + '" y1="34" y2="' + Y0 + '"/>');
      out.push(text("lab", x + 6, 44, vi ? "trung bình" : "mean", "start"));
      x = px(m.curve);
      out.push('<line stroke-width="2" stroke-dasharray="5 4" ' + ink("stroke", CURVE) + ' x1="' + x.toFixed(1) + '" x2="' + x.toFixed(1) + '" y1="24" y2="' + Y0 + '"/>');
      out.push(text("lab", x + 6, 26, vi ? "đường cong xuống dưới một bản" : "the curve falls below one", "start"));
      return out.join("");
    },
  };
})());
