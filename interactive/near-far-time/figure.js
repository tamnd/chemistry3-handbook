/* O2, chapter 8: the shares of the near and the far product against time, when the way back from the near product gets faster or slower. The enone E
   goes to N (constant 1.0) and to F (0.10), N goes back with `back` and F with 0.0002. The two rates of the way to the end are the roots of
   x*x - (sum of the four constants)*x + D = 0. The still twin is figs/O2/o2-08-two-counts-in-time.py. */
chbFigure("near-far-time", (function () {
  var KN = 1.0, KF = 0.10, BF = 0.0002, W = 420, H = 240, X0 = 44, X1 = 404, Y0 = 188, Y1 = 40, LO = -1, HI = 3.5;
  var NEAR = "#B45309", FAR = "#1D4ED8";

  // The share of a product at the time t: its share at the end, and two parts that die away. k is the constant of the way to it.
  function curve(back, which) {
    var s = KN + KF + back + BF, D = KN * BF + KF * back + back * BF, w = Math.sqrt(s * s - 4 * D), a = (s + w) / 2, b = D / a;
    var end = (which === "N" ? KN * BF : KF * back) / D, k = which === "N" ? KN : KF, p = (k - b * end) / (a - b), q = end - p;
    // y = end - p exp(-a t) - q exp(-b t), with p + q = end and a p + b q = k
    return function (t) { return end - p * Math.exp(-a * t) - q * Math.exp(-b * t); };
  }
  function meet(back) {                                  // the logarithm of the time at which both are the same, or null
    if (back <= 0) return null;
    var n = curve(back, "N"), f = curve(back, "F"), lo = LO, hi = 5, k, mid;
    for (k = 0; k < 60; k++) { mid = (lo + hi) / 2; if (n(Math.pow(10, mid)) > f(Math.pow(10, mid))) lo = mid; else hi = mid; }
    return lo;
  }
  function top(back) {                                   // the logarithm of the time at which the near product has its top
    var n = curve(back, "N"), best = LO, u;
    for (u = LO; u <= HI + 1e-9; u += 0.01) if (n(Math.pow(10, u)) > n(Math.pow(10, best))) best = u;
    return best;
  }
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var t = Math.pow(10, v.time), c = meet(v.back), n = curve(v.back, "N")(t), f = curve(v.back, "F")(t);
      return { near: 100 * n, far: 100 * f, say: v.back <= 0 ? "stay" : v.time >= c ? "far" : v.time > top(v.back) ? "back" : "early" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function X(u) { return X0 + (X1 - X0) * (u - LO) / (HI - LO); }
      function Y(s) { return Y0 - (Y0 - Y1) * s; }
      function text(x, y, word, hex, anchor) {
        out.push('<text class="lab" text-anchor="' + (anchor || "middle") + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '" ' + (hex ? ink("fill", hex, "font-size:13px") : 'style="font-size:13px"') + ">" + word + "</text>");
      }
      function line(a, b, c, d, wide) { out.push('<line class="line" style="stroke-width:' + wide + '" x1="' + t.f2(a) + '" y1="' + t.f2(b) + '" x2="' + t.f2(c) + '" y2="' + t.f2(d) + '"/>'); }
      line(X0, Y1 - 4, X0, Y0, 1); line(X0, Y0, X1, Y0, 1);
      [0, 50, 100].forEach(function (s) { line(X0 - 4, Y(s / 100), X0, Y(s / 100), 1); text(X0 - 8, Y(s / 100) + 4.5, String(s), "", "end"); });
      [-1, 0, 1, 2, 3].forEach(function (u) { line(X(u), Y0, X(u), Y0 + 4, 1); text(X(u), Y0 + 18, u < 0 ? (vi ? "0,1" : "0.1") : String(Math.pow(10, u)), ""); });
      text(12, 20, vi ? "phần, %" : "share, %", "", "start");
      text((X0 + X1) / 2, H - 9, vi ? "thời gian" : "time", "");
      [["N", NEAR, "", vi ? "sản phẩm gần" : "near product", 170], ["F", FAR, "7 5", vi ? "sản phẩm xa" : "far product", 300]].forEach(function (one) {
        var f = curve(v.back, one[0]), d = "";
        for (var k = 0; k <= 180; k++) { var u = LO + (HI - LO) * k / 180; d += (k ? " L" : "M") + t.f2(X(u)) + " " + t.f2(Y(f(Math.pow(10, u)))); }
        out.push('<path d="' + d + '" fill="none" stroke-width="2.6"' + (one[2] ? ' stroke-dasharray="' + one[2] + '"' : "") + " " + ink("stroke", one[1]) + "/>");
        out.push('<line x1="' + (one[4] - 34) + '" y1="16" x2="' + (one[4] - 6) + '" y2="16" stroke-width="2.6"' + (one[2] ? ' stroke-dasharray="' + one[2] + '"' : "") + " " + ink("stroke", one[1]) + "/>");
        text(one[4], 20, one[3], one[1], "start");
      });
      var c = meet(v.back), n = curve(v.back, "N");
      if (c !== null && c < HI) out.push('<circle cx="' + t.f2(X(c)) + '" cy="' + t.f2(Y(n(Math.pow(10, c)))) + '" r="8" fill="none" class="line" style="fill:none;stroke-width:1.6"/>');
      out.push('<line class="line" stroke-dasharray="2 4" style="stroke-width:1.2" x1="' + t.f2(X(v.time)) + '" y1="' + (Y1 - 6) + '" x2="' + t.f2(X(v.time)) + '" y2="' + Y0 + '"/>');
      [["near", NEAR], ["far", FAR]].forEach(function (one) {
        out.push('<circle cx="' + t.f2(X(v.time)) + '" cy="' + t.f2(Y(m[one[0]] / 100)) + '" r="5" ' + ink("fill", one[1]) + "/>");
      });
      return out.join("");
    },
  };
})());
