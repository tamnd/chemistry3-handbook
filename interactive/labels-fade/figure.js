/* B3, chapter 1: what is left of two radioactive labels, day by day. The half-lives are 14.27 and 87.37 days.
   The still twin is figs/B3/b3-01-labels-fade.py. */
chbFigure("labels-fade", (function () {
  var W = 440, H = 280, X0 = 50, Y0 = 232, GW = 370, GH = 185, DAYS = 90, P = 14.27, S = 87.37, INK = ["#C2410C", "#A16207"];
  function left(t, half) { return 100 * Math.pow(2, -t / half); }
  function X(t) { return X0 + GW * t / DAYS; }
  function Y(a) { return Y0 - GH * a / 100; }
  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = left(v.day, P), s = left(v.day, S);
      return { p: p, s: s, back: 100 / p, say: v.day === 0 ? "start" : p > 50 ? "early" : p > 10 ? "half" : "late" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      for (k = 0; k <= 4; k++) out += '<line class="grid" x1="' + X0 + '" x2="' + (X0 + GW) + '" y1="' + Y(25 * k) + '" y2="' + Y(25 * k) + '"/>' + text(X0 - 6, Y(25 * k) + 4, 25 * k, "end");
      for (k = 0; k <= 84; k += 14) out += text(X(k), Y0 + 17, k);
      out += '<path class="axis" fill="none" d="M' + X0 + " " + (Y0 - GH) + "V" + Y0 + "H" + (X0 + GW) + '"/>' + text(X0 + GW / 2, 272, vi ? "ngày" : "days") + text(X0 - 40, 22, vi ? "phần trăm nhãn còn lại" : "percent of the label that is left", "start");
      [P, S].forEach(function (half, i) {
        var d = [];
        for (var a = 0; a <= DAYS; a++) d.push(X(a).toFixed(1) + " " + Y(left(a, half)).toFixed(1));
        out += '<path fill="none" stroke-width="2.4" ' + mix("stroke", INK[i]) + ' d="M' + d.join("L") + '"/>';
      });
      out += '<line class="axis" stroke-dasharray="4 4" x1="' + X(v.day).toFixed(1) + '" x2="' + X(v.day).toFixed(1) + '" y1="' + (Y0 - GH) + '" y2="' + Y0 + '"/>';
      [m.p, m.s].forEach(function (a, i) { out += '<circle r="5.5" cx="' + X(v.day).toFixed(1) + '" cy="' + Y(a).toFixed(1) + '" ' + mix("fill", INK[i]) + "/>"; });
      return out + text(X(61), Y(71), "³⁵S", "start") + text(X(30), Y(12), "³²P", "end");
    },
  };
})());
