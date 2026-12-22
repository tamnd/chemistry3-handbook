/* F1, chapter 12: the exponential for polonium-210 and its sum with as many terms as the reader likes. The bars below are the
   terms at the chosen day: each hangs where the one before has ended. */
chbFigure("count-the-terms", (function () {
  var W = 420, H = 270, X0 = 44, X1 = 392, Y0 = 158, Y1 = 26, END = 400;
  var K = Math.LN2 / 138.3763;                 // 1/d, polonium-210
  var EXACT = "#0F6868", SUM = "#B3471B";

  function term(u, k) { var x = 1, i; for (i = 1; i <= k; i++) x *= -u / i; return x; }
  function sum(u, n) { var s = 0, k; for (k = 0; k < n; k++) s += term(u, k); return s; }
  function X(t) { return X0 + (X1 - X0) * t / END; }
  function Y(q) { return Y0 - (Y0 - Y1) * q; }
  function mix(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = K * v.t, s = sum(u, v.n), e = Math.exp(-u), next = Math.abs(term(u, v.n)), off = 100 * (s - e);
      return { n: v.n, t: v.t, sum: 100 * s, exact: 100 * e, next: 100 * next, off: Math.abs(off),
        say: v.t === 0 ? "start" : u >= v.n ? "early" : Math.abs(off) < 1 ? "good" : off > 0 ? "high" : "low" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], pts = [], run = [], u = K * v.t, i, s, end, lo = 0, hi = 0, at = 0, a, b, w, mid, scale;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 0.5, 1].forEach(function (y) {
        if (y) out.push('<line class="grid" x1="' + X0 + '" y1="' + Y(y) + '" x2="' + X1 + '" y2="' + Y(y) + '"/>');
        out.push(text("num", X0 - 6, Y(y) + 3.5, 100 * y + "", "end"));
      });
      [0, 100, 200, 300, 400].forEach(function (x) {
        if (x) out.push('<line class="grid" x1="' + X(x) + '" y1="' + Y0 + '" x2="' + X(x) + '" y2="' + Y1 + '"/>');
        out.push(text("num", X(x), Y0 + 13, x));
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 6) + '"/>');
      out.push(text("lab", X0, 13, vi ? "phần còn lại (%)" : "share left (%)", "start") + text("lab", X1 + 8, Y0 + 27, '<tspan class="it">t</tspan> (d)', "end"));
      for (i = 0; i <= 200; i++) pts.push(t.f2(X(2 * i)) + "," + t.f2(Y(Math.exp(-K * 2 * i))));
      out.push('<polyline fill="none" stroke-width="3.4" stroke="' + EXACT + '" style="stroke:' + mix(EXACT) + '" points="' + pts.join(" ") + '"/>');
      for (i = 0; i <= 400; i++) {
        s = sum(K * i, v.n);
        if (s < 0 || s > 1.0001) break;
        run.push(t.f2(X(i)) + "," + t.f2(Y(s)));
      }
      out.push('<polyline fill="none" stroke-width="1.6" stroke="' + SUM + '" style="stroke:' + mix(SUM) + '" points="' + run.join(" ") + '"/>');
      out.push('<line class="ref" x1="' + t.f2(X(v.t)) + '" y1="' + Y0 + '" x2="' + t.f2(X(v.t)) + '" y2="' + Y1 + '"/>');
      s = sum(u, v.n);
      if (s >= 0 && s <= 1) out.push('<circle class="dot" r="3.8" cx="' + t.f2(X(v.t)) + '" cy="' + t.f2(Y(s)) + '"/>');
      // the terms, each from the end of the one before, on a scale that holds them all
      for (i = 0; i < v.n; i++) { at += term(u, i); lo = Math.min(lo, at); hi = Math.max(hi, at); }
      scale = (X1 - X0) / (hi - lo);
      out.push(text("num", X0, 188, vi ? "các số hạng, nối tiếp nhau" : "the terms, one after the other", "start"));
      function Z(q) { return X0 + (q - lo) * scale; }
      w = Math.min(8, 56 / v.n);
      at = 0;
      for (i = 0; i < v.n; i++) {
        a = at; b = at + term(u, i); at = b;
        mid = 200 + 56 * (i + 0.5) / v.n;
        out.push('<rect x="' + t.f2(Math.min(Z(a), Z(b))) + '" y="' + t.f2(mid - w / 2) + '" width="' + t.f2(Math.max(0.6, Math.abs(Z(b) - Z(a)))) + '" height="' + t.f2(w) +
          '" fill="' + (i % 2 ? SUM : EXACT) + '" style="fill:' + mix(i % 2 ? SUM : EXACT) + '"/>');
      }
      a = Z(Math.exp(-u));
      out.push('<line class="ref" x1="' + t.f2(a) + '" y1="196" x2="' + t.f2(a) + '" y2="258"/>');
      out.push('<line class="muted" x1="' + t.f2(Z(0)) + '" y1="196" x2="' + t.f2(Z(0)) + '" y2="258"/>' + text("num", Z(0), 268, "0"));
      if (Math.abs(a - Z(0)) > 16) out.push(text("num", a, 268, t.num(m.exact, 1) + " %"));
      return out.join("");
    },
  };
})());
