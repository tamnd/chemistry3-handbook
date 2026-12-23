/* F1, chapter 12: the share of polonium-210 that is left, a tangent that the reader moves, and the gap after a step and after
   half of it. The bars on the right are enlarged; the small one is stacked four times beside the large one. */
chbFigure("tangent-gap", (function () {
  var W = 420, H = 232, X0 = 40, X1 = 268, Y0 = 188, Y1 = 26, END = 300;
  var K = Math.LN2 / 138.3763;                 // 1/d, polonium-210
  var EXACT = "#0F6868", LINE = "#B3471B", GAP = "#5B3E8C";

  function share(t) { return Math.exp(-K * t); }
  function gap(p, s) { return share(p) * (Math.expm1(-K * s) + K * s); }
  function X(t) { return X0 + (X1 - X0) * t / END; }
  function Y(q) { return Y0 - (Y0 - Y1) * q; }
  function mix(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(x1, y1, x2, y2, hex, w) {
    return '<line x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '" stroke-width="' + w +
      '" stroke="' + hex + '" style="stroke:' + mix(hex) + '"/>';
  }
  function bar(x, y, w, h) {
    return '<rect x="' + x.toFixed(2) + '" y="' + y.toFixed(2) + '" width="' + w + '" height="' + h.toFixed(2) + '" fill="' + GAP + '" style="fill:' +
      mix(GAP) + '" stroke="var(--paper, #fff)" stroke-width="1"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var one = gap(v.p, v.s), half = gap(v.p, v.s / 2);
      return { p: v.p, s: v.s, half: v.s / 2, gap: 100 * one, small: 100 * half, ratio: one / half,
        say: one / half >= 3.8 ? "four" : "fewer" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], pts = [], i, q = share(v.p), a, b, big = 132, unit;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 0.5, 1].forEach(function (y) {
        if (y) out.push('<line class="grid" x1="' + X0 + '" y1="' + Y(y) + '" x2="' + X1 + '" y2="' + Y(y) + '"/>');
        out.push(text("num", X0 - 6, Y(y) + 3.5, 100 * y + "", "end"));
      });
      [0, 100, 200, 300].forEach(function (x) {
        if (x) out.push('<line class="grid" x1="' + X(x) + '" y1="' + Y0 + '" x2="' + X(x) + '" y2="' + Y1 + '"/>');
        out.push(text("num", X(x), Y0 + 14, x));
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 6) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 6) + '"/>');
      out.push(text("lab", X1 + 6, Y0 + 30, '<tspan class="it">t</tspan> (d)', "end"));
      out.push(text("lab", X0, 13, vi ? "phần còn lại (%)" : "share left (%)", "start"));
      for (i = 0; i <= 100; i++) pts.push(t.f2(X(3 * i)) + "," + t.f2(Y(share(3 * i))));
      out.push('<polyline fill="none" stroke-width="1.8" stroke="' + EXACT + '" style="stroke:' + mix(EXACT) + '" points="' + pts.join(" ") + '"/>');
      // the tangent, inside the frame
      a = Math.max(0, v.p - (1 / q - 1) / K);
      b = Math.min(END, v.p + 1 / K);
      out.push(line(X(a), Y(q * (1 - K * (a - v.p))), X(b), Y(q * (1 - K * (b - v.p))), LINE, 1.6));
      [v.s / 2, v.s].forEach(function (s) {
        out.push(line(X(v.p + s), Y(Math.max(q * (1 - K * s), 0)), X(v.p + s), Y(share(v.p + s)), GAP, 3.4));
      });
      out.push('<circle class="dot" r="4" cx="' + t.f2(X(v.p)) + '" cy="' + t.f2(Y(q)) + '"/>');
      // the bars on their own
      unit = big / (4 * gap(v.p, v.s / 2));
      out.push('<line class="axis" x1="298" y1="' + Y0 + '" x2="412" y2="' + Y0 + '"/>');
      out.push(bar(312, Y0 - unit * gap(v.p, v.s), 24, unit * gap(v.p, v.s)));
      for (i = 0; i < 4; i++) out.push(bar(366, Y0 - (i + 1) * big / 4, 24, big / 4));
      out.push(text("num", 324, Y0 + 14, t.num(v.s, 0) + " d") + text("num", 378, Y0 + 14, "4 × " + t.num(v.s / 2, v.s % 2 ? 1 : 0) + " d"));
      out.push(text("lab", 354, Y0 - big - 24, vi ? "khoảng hở, phóng to" : "the gap, enlarged"));
      return out.join("");
    },
  };
})());
